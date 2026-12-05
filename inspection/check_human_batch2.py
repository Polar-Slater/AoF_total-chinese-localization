"""Validate the Ogre/tutorial ending and secret return branch against original resources."""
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
LEVELS = ['Level06', 'Level07', 'Level08a', 'Level08b', 'LevelSecret02', 'LevelSecret03', 'LevelSecret04', 'LevelDefeat']
GROUPS = ['H02_Ogre_damage', 'H02_Ogre_death']


def normalize(value):
    return ''.join(html.unescape(re.sub(r'<[^>]+>', ' ', value)).split())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game', required=True, type=Path)
    args = parser.parse_args()
    with contextlib.redirect_stdout(io.StringIO()):
        build = runpy.run_path(str(ROOT / 'build_translation.py'))
    read = build['read_properties']
    sources, translations = {}, {}
    with ZipFile(args.game / 'data/aof-human.zip') as archive:
        for stem in ['humancampaign', 'humancampaign-conversations']:
            p = ROOT / f'source/aof-human/{stem}-en.properties'
            assert p.read_bytes() == archive.read('com/aof/resource/text/i18n/' + p.name)
            sources[stem] = read(p, 'cp1252')
            translations[stem] = read(ROOT / f'translation/{stem}-zh.properties')
        root = ET.fromstring(archive.read('com/aof/resource/campaign/humancampaign.xml'))
        levels = {n.get('name'): n for n in root.findall('levels')}
        counts, excluded, images, flags = {}, [], [], []
        for name in LEVELS + GROUPS:
            is_level = name in LEVELS
            node = levels[name] if is_level else ET.fromstring(archive.read('com/aof/resource/conversation/' + name + '.xml'))
            stem = 'humancampaign' if is_level else 'humancampaign-conversations'
            fields = {}
            if is_level:
                for field in ['text', 'location.name', 'selection-text']:
                    value = node.findtext(field.replace('.', '/'))
                    if value and value.strip():
                        key = name + '.' + field
                        if field == 'text' and name in ['Level06', 'LevelSecret02', 'LevelSecret03']:
                            assert key not in sources[stem]
                            excluded.append(key)
                        else:
                            fields[key] = value
            else:
                assert not node.findall('.//commands')
            for i, c in enumerate(node.findall('conversations')):
                if c.find('event-file-name') is not None and not c.findtext('text'):
                    images.append(f'{name}.conversations.{i}')
                for flag in ['ignore-dead', 'ignore-focus']:
                    if c.findtext(flag) == 'true':
                        flags.append(f'{name}.conversations.{i}.{flag}')
                for field in ['name', 'text', 'selection-text']:
                    value = c.findtext(field)
                    if value and value.strip():
                        fields[f'{name}.conversations.{i}.{field}'] = value
            for t in node.findall('triggers'):
                for field in ['text', 'description']:
                    if t.get(field):
                        fields[f'{name}.triggers.{t.get("type")}.{field}'] = t.get(field)
            assert set(fields) == {k for k in sources[stem] if k.startswith(name + '.')}, name
            for key, value in fields.items():
                assert normalize(value) == normalize(sources[stem][key]), key
                assert key in translations[stem], key
            counts[name] = len(fields)
        assert images == ['Level08a.conversations.0']
        assert flags == ['H02_Ogre_damage.conversations.1.ignore-dead', 'H02_Ogre_death.conversations.2.ignore-focus']
        expected = {
            'Level06.on-init': [
                'give-unit-attribute Jacob ConversationOnDamage,HXX_Jacob_damage',
                'give-unit-attribute Jacob ConversationOnDeath,HXX_Jacob_death',
                'give-unit-attribute Edward ConversationOnDamage,HXX_Edward_damage',
                'give-unit-attribute Sir_Edward ConversationOnDamage,HXX_SirEdward_damage',
                'give-unit-attribute Edward ConversationOnTurn,HXX_Edward_impatient,10',
                'give-unit-attribute Sir_Edward ConversationOnTurn,HXX_SirEdward_impatient,10',
                'give-unit-attribute Marcos ConversationOnDamage,HXX_Marcos_damage'],
            'Level06.on-win': ['give-unit-experience * 25', 'goto Level07'],
            'Level06.on-lose': ['goto ${defeat-level-name}'],
            'Level06.on-battle-task-1': ['give-gold 200'],
            'Level06.on-battle-task-2': ['give-item RingOfProtectionItem'],
            'Level07.on-exit': ['remove-unit-attribute Edward Slayer', 'give-unit-attribute Edward Slayer,Ogres',
                'give-unit-attribute Edward OgreHeadItem', 'unlock-achievement OgreHeadAchievement',
                'unlock-level Level08a', 'goto-world-map'],
            'Level08a.on-exit': ['lock-level *', 'give-unit-attribute Edward RingOfStrengthItem', 'goto Level08b'],
            'Level08b.on-exit': ['set-val tutorial', 'remove-unit-attribute * DisableCapture', 'give-gold 500',
                'unlock-level Level09a', 'unlock-level Level13', 'goto-world-map'],
            'LevelSecret02.on-win': ['give-unit-experience * 25', 'unlock-level Level05', 'goto-world-map'],
            'LevelSecret02.on-lose': ['give-unit marine Dan', 'give-unit marine Tom', 'give-unit marine Les', 'goto LevelSecret03'],
            'LevelSecret03.on-win': ['give-unit-experience * 125', 'goto LevelSecret04'],
            'LevelSecret03.on-lose': ['goto ${defeat-level-name}'],
            'LevelSecret03.on-battle-task-1': ['noop'],
            'LevelSecret04.on-exit': ['unlock-level Level05', 'goto-world-map'],
            'LevelDefeat.on-init': ['play-conversation SXX_Defeat_difficulty'],
            'LevelDefeat.on-exit': ['unlock-achievement BattleLostAchievement', 'end-game'],
        }
        commands = {name + '.' + t.get('type'): [c.text.strip() for c in t.findall('commands')]
                    for name in LEVELS for t in levels[name].findall('triggers')}
        assert commands == expected, 'Routes or rewards changed'
        conditions = {name + '.' + t.get('type'): t.get('condition') for name in LEVELS
                      for t in levels[name].findall('triggers') if t.get('condition')}
        assert conditions == {
            'Level06.on-battle-task-1': "(${battle-enemy-type-ogre-count}=='0')AND(${battle-turn-number}LESS_EQUAL_8)",
            'Level06.on-battle-task-2': "(${battle-enemy-type-treasurechest-count}=='0')",
            'LevelSecret03.on-battle-task-1': "(${battle-over}=='true')"}
        assert not any(c.get('condition') for name in LEVELS for c in levels[name].iter('commands'))
        groups = {k.split('.conversations.')[0] for k in sources['humancampaign-conversations'] if '.conversations.' in k}
        boards = {}
        for level, board, expected_refs in [
            ('Level06', 'H02_Ogre_Lair', {'H02_Ogre_damage': 1, 'H02_Ogre_death': 1}),
            ('LevelSecret02', 'H01_Goblin_Hunter', {'H01_Goblin_panic': 3, 'H01_TreasureChest_damage': 1}),
            ('LevelSecret03', 'H16S_Hellish_Arena', {})]:
            assert levels[level].findtext('board-file') == board + '.brd'
            assert levels[level].findtext('board-team') == 'Edward'
            raw = archive.read('com/aof/resource/board/' + board + '.brd')
            assert raw.startswith(b'BAT-ZIP-')
            payload = zlib.decompress(raw[8:])
            assert payload.startswith(bytes.fromhex('aced0005'))
            found = {}
            for group in sorted(groups):
                encoded = group.encode('ascii')
                count = payload.count(b'\x74' + len(encoded).to_bytes(2, 'big') + encoded)
                if count:
                    found[group] = count
                    assert any(k.startswith(group + '.') for k in translations['humancampaign-conversations'])
            assert found == expected_refs, (board, found)
            boards[board] = found
        for command in commands['Level06.on-init']:
            group = command.split(',')[1]
            assert any(k.startswith(group + '.') for k in translations['humancampaign-conversations'])
        assert any(k.startswith('SXX_Defeat_difficulty.') for k in build['runtime_values']['shared-conversations-zh.properties'])
        for target in ['Level05', 'Level09a', 'Level13']:
            assert target in levels
    report = {'content_entries': counts, 'total_added_content_entries': sum(counts.values()),
              'excluded_internal_xml_fields': excluded, 'image_only_indices_preserved': images,
              'dialogue_flags_preserved': flags, 'reviewed_commands': commands,
              'reviewed_conditions': conditions, 'serialized_board_references': boards,
              'existing_dependencies': 'Seven HXX groups, both H01 groups and SXX_Defeat_difficulty already translated.',
              'limits': ['Dynamic defeat-level-name target not established by these XML fields.',
                        'LevelSecret04 says fighting Goblins again, but only unlocks Level05 and returns to map.',
                        'Treasure objective says find; condition checks no remaining enemy treasurechest objects.',
                        'Runtime triggers, narrative route compatibility and layout not tested.']}
    (ROOT / 'inspection/human-batch2-xml-validation.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print('PASS:', sum(counts.values()), 'new entries; eight levels, two dialogue groups, three boards and all reviewed routes.')


if __name__ == '__main__':
    main()
