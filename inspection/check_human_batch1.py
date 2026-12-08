"""Check the Human opening, tutorial choices and first battle against installed resources."""
import argparse
import contextlib
import html
import io
import json
from pathlib import Path
import re
import runpy
import xml.etree.ElementTree as ET
import zlib
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
LEVELS = ['Level00', 'Level01a', 'Level01b', 'Level03b', 'Level04', 'Level05', 'LevelSecret01']
GROUPS = ['H00_Paladin_death', 'H01_Goblin_panic', 'H01_TreasureChest_damage',
          'HXX_Edward_damage', 'HXX_Edward_impatient', 'HXX_Jacob_damage',
          'HXX_Jacob_death', 'HXX_Marcos_damage', 'HXX_SirEdward_damage', 'HXX_SirEdward_impatient']


def normalize(value):
    return ''.join(html.unescape(re.sub(r'<[^>]+>', ' ', value)).split())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game', type=Path, required=True)
    args = parser.parse_args()
    with contextlib.redirect_stdout(io.StringIO()):
        build = runpy.run_path(str(ROOT / 'build_translation.py'))
    read = build['read_properties']
    source, translated = {}, {}
    with ZipFile(args.game / 'data/aof-human.zip') as archive:
        for stem in ['humancampaign', 'humancampaign-conversations']:
            path = ROOT / f'source/aof-human/{stem}-en.properties'
            assert path.read_bytes() == archive.read('com/aof/resource/text/i18n/' + path.name), ('Stale reference', stem)
            source[stem] = read(path, 'cp1252')
            translated[stem] = read(ROOT / f'translation/{stem}-zh.properties')
        campaign = ET.fromstring(archive.read('com/aof/resource/campaign/humancampaign.xml'))
        nodes = {n.get('name'): n for n in campaign.findall('levels')}
        assert campaign.findtext('start-level') == 'Level00'
        for key in ['title', 'description']:
            assert normalize(campaign.findtext(key)) == normalize(source['humancampaign'][key])
        counts, images, exclusions = {}, [], []
        source_only = ['Level04.triggers.on-battle-task-2.text']
        for name in LEVELS + ['Level02']:
            level = nodes[name]
            fields = {}
            for field in ['text', 'location.name', 'selection-text']:
                value = level.findtext(field.replace('.', '/'))
                if value and value.strip():
                    if field == 'text' and name in ['Level00', 'Level04']:
                        assert name + '.text' not in source['humancampaign']
                        exclusions.append(name + '.text: internal battle summary absent from English properties')
                    else:
                        fields[name + '.' + field] = value
            for index, conversation in enumerate(level.findall('conversations')):
                if conversation.find('event-file-name') is not None and not conversation.findtext('text'):
                    images.append(f'{name}.conversations.{index}')
                for field in ['name', 'text', 'selection-text']:
                    value = conversation.findtext(field)
                    if value and value.strip():
                        fields[f'{name}.conversations.{index}.{field}'] = value
            for trigger in level.findall('triggers'):
                for field in ['text', 'description']:
                    if trigger.get(field):
                        fields[f'{name}.triggers.{trigger.get("type")}.{field}'] = trigger.get(field)
            expected = {k for k in source['humancampaign'] if k.startswith(name + '.')}
            assert set(fields) == expected - set(source_only), ('Level fields changed', name)
            for key, value in fields.items():
                assert normalize(value) == normalize(source['humancampaign'][key]), ('XML/source mismatch', key)
                assert key in translated['humancampaign']
            assert expected <= translated['humancampaign'].keys()
            counts[name] = len(expected)
        assert source['humancampaign'][source_only[0]] == '100 gp: Open Treasure Chest'
        assert images == ['Level04.conversations.0']
        dialogue_counts, ignore_focus = {}, []
        for group in GROUPS:
            root = ET.fromstring(archive.read('com/aof/resource/conversation/' + group + '.xml'))
            assert not root.findall('.//commands')
            fields = set()
            for index, conversation in enumerate(root.findall('conversations')):
                assert conversation.find('event-file-name') is None
                if conversation.findtext('ignore-focus') == 'true':
                    ignore_focus.append(f'{group}.conversations.{index}')
                for field in ['name', 'text', 'selection-text']:
                    value = conversation.findtext(field)
                    if value and value.strip():
                        key = f'{group}.conversations.{index}.{field}'
                        assert normalize(value) == normalize(source['humancampaign-conversations'][key]), key
                        assert key in translated['humancampaign-conversations']
                        fields.add(key)
            assert fields == {k for k in source['humancampaign-conversations'] if k.startswith(group + '.')}
            dialogue_counts[group] = len(fields)
        boards = {}
        all_groups = {k.split('.conversations.')[0] for k in source['humancampaign-conversations'] if '.conversations.' in k}
        for board, expected in {'H00_Intro': {'H00_Paladin_death': 1},
                                'H01_Goblin_Hunter': {'H01_Goblin_panic': 3, 'H01_TreasureChest_damage': 1}}.items():
            raw = archive.read('com/aof/resource/board/' + board + '.brd')
            assert raw.startswith(b'BAT-ZIP-')
            data = zlib.decompress(raw[8:])
            assert data.startswith(bytes.fromhex('aced0005'))
            found = {}
            for group in sorted(all_groups):
                encoded = group.encode('ascii')
                count = data.count(b'\x74' + len(encoded).to_bytes(2, 'big') + encoded)
                if count:
                    found[group] = count
            assert found == expected, ('Board references changed', board, found)
            boards[board] = found
        commands = {name + '.' + t.get('type'): [c.text.strip() for c in t.findall('commands')]
                    for name in LEVELS + ['Level02'] for t in nodes[name].findall('triggers')}
        routes = {
            'Level00.on-win': ['goto Level01a'], 'Level00.on-lose': ['goto Level01a'],
            'Level01b.on-exit': ['lock-level *', 'give-gold 500 true', 'goto Level02'],
            'Level02.on-exit': ['goto Level03b'], 'Level03b.on-exit': ['goto Level04'],
            'Level04.on-win': ['give-unit-experience * 25', 'unlock-level Level05', 'goto-world-map'],
            'Level04.on-lose': ['goto LevelSecret01'], 'Level04.on-battle-task-1': ['give-item LifePotionItem'],
            'Level05.on-exit': ['lock-level *', 'goto Level06'],
            'LevelSecret01.on-exit': ['give-gold -10000000', 'remove-units-but-heroes *',
                'upgrade-unit [+Hero]Edward blackknight',
                'set-val edward-conversation-portrait humancampaign-edward-blackknight.png',
                'set-val edward-night-conversation-portrait humancampaign-edward-blackknight-night.png',
                'unlock-achievement BlackKnightAchievement', 'goto LevelSecret02'],
        }
        for key, expected in routes.items():
            assert commands[key] == expected, ('Route changed', key)
        common = ['give-unit knight Edward true', 'give-unit-attribute Edward Hero,1',
                  'give-unit-attribute Edward Brave', 'give-unit-attribute Edward Loyal']
        portraits = ['set-val edward-conversation-portrait humancampaign-edward.png',
                    'set-val edward-night-conversation-portrait humancampaign-edward-night.png',
                    'give-unit-attribute Edward NobilityPatentItem true']
        assert commands['Level01a.on-select-1'] == ['set-val tutorial yes'] + common + [
            'give-unit-attribute Edward DisableCapture'] + portraits + ['unlock-level Level01b', 'goto-world-map']
        assert commands['Level01a.on-select-2'] == common + portraits + [
            'give-unit-attribute Edward RingOfProtectionItem true', 'give-unit-attribute Edward LifePotionItem true',
            'give-unit-experience-direct * 210', 'unlock-level Level09a', 'unlock-level Level13',
            'give-gold 2000', 'goto-world-map']
        expected_init = [
            'give-unit-attribute Jacob ConversationOnDamage,HXX_Jacob_damage',
            'give-unit-attribute Jacob ConversationOnDeath,HXX_Jacob_death',
            'give-unit-attribute Edward ConversationOnDamage,HXX_Edward_damage',
            'give-unit-attribute Sir_Edward ConversationOnDamage,HXX_SirEdward_damage',
            'give-unit-attribute Edward ConversationOnTurn,HXX_Edward_impatient,10',
            'give-unit-attribute Sir_Edward ConversationOnTurn,HXX_SirEdward_impatient,10',
            'give-unit-attribute Marcos ConversationOnDamage,HXX_Marcos_damage']
        assert commands['Level04.on-init'] == expected_init
        assert len(commands) == len(routes) + 3
        task_condition = "(${battle-enemy-race-Goblins-count}=='0')AND(${battle-turn-number}LESS_EQUAL_6)"
        assert nodes['Level04'].find("triggers[@type='on-battle-task-1']").get('condition') == task_condition
        for name in LEVELS + ['Level02']:
            for trigger in nodes[name].findall('triggers'):
                if (name, trigger.get('type')) != ('Level04', 'on-battle-task-1'):
                    assert trigger.get('condition') is None
                assert all(c.get('condition') is None for c in trigger.findall('commands'))
        for target in ['Level06', 'LevelSecret02', 'Level09a', 'Level13']:
            assert target in nodes
    report = {
        'level_content_entries': counts, 'title_and_description_entries': 2,
        'dialogue_content_entries': dialogue_counts,
        'total_added_content_entries': sum(counts.values()) + 2 + sum(dialogue_counts.values()),
        'source_only_keys_without_current_level_xml': source_only,
        'source_only_limit': 'Treasure Chest task label retained from English; no corresponding current level task or reward command verified.',
        'excluded_internal_xml_fields': exclusions, 'image_only_indices_preserved': images,
        'ignore_focus_indices_preserved': ignore_focus, 'serialized_board_reference_counts': boards,
        'reviewed_commands': commands, 'reviewed_task_condition': task_condition,
        'task_wording_correction': 'Healing Brew deadline includes turn six, following LESS_EQUAL_6.',
        'next_level_dependencies_not_translated': ['Level06', 'LevelSecret02', 'Level09a', 'Level13'],
        'runtime': 'Not tested. Board string references and init commands do not establish actual triggering or character availability.'}
    (ROOT / 'inspection/human-batch1-xml-validation.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print('PASS:', report['total_added_content_entries'], 'content entries; tutorial choices, ten dialogue groups and five serialized board references.')


if __name__ == '__main__':
    main()
