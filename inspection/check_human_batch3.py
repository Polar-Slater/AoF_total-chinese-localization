"""Validate Wolves Problem, its shop, rewards, recruitment and Warg dialogue."""
import argparse
import contextlib
import io
import json
from pathlib import Path
import runpy
import xml.etree.ElementTree as ET
import zlib
from zipfile import ZipFile
from check_human_batch2 import normalize

ROOT = Path(__file__).resolve().parents[1]
LEVELS = ['Level09a', 'Level09b', 'Level10', 'Level11']
GROUP = 'H03_Warg_death'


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
        nodes = {n.get('name'): n for n in root.findall('levels')}
        nodes[GROUP] = ET.fromstring(archive.read('com/aof/resource/conversation/' + GROUP + '.xml'))
        counts, flags, excluded = {}, [], []
        for name in LEVELS + [GROUP]:
            node = nodes[name]
            stem = 'humancampaign' if name in LEVELS else 'humancampaign-conversations'
            fields = {}
            for field in ['text', 'location.name', 'selection-text']:
                value = node.findtext(field.replace('.', '/'))
                if value and value.strip():
                    key = name + '.' + field
                    if key == 'Level10.text':
                        assert key not in sources[stem]
                        excluded.append(key)
                    else:
                        fields[key] = value
            for i, c in enumerate(node.findall('conversations')):
                assert c.find('event-file-name') is None
                for flag in ['ignore-focus', 'ignore-dead']:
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
        assert counts == {'Level09a': 2, 'Level09b': 0, 'Level10': 12, 'Level11': 1, GROUP: 4}
        assert flags == ['Level10.conversations.1.ignore-focus', 'Level10.conversations.3.ignore-focus']
        assert not nodes[GROUP].findall('.//commands')
        assert nodes['Level09a'].findtext('location/optional') == 'true'
        assert [(n.get('type'), n.get('number')) for n in nodes['Level09b'].findall('units')] == [('footman', '5'), ('bowman', '2')]
        assert [n.get('type') for n in nodes['Level09b'].findall('items')] == ['QualitySwordItem', 'QualityGreatSwordItem', 'RingOfStrengthItem']
        expected_init = [
            'give-unit-attribute Jacob ConversationOnDamage,HXX_Jacob_damage',
            'give-unit-attribute Jacob ConversationOnDeath,HXX_Jacob_death',
            'give-unit-attribute Edward ConversationOnDamage,HXX_Edward_damage',
            'give-unit-attribute Sir_Edward ConversationOnDamage,HXX_SirEdward_damage',
            'give-unit-attribute Edward ConversationOnTurn,HXX_Edward_impatient,16',
            'give-unit-attribute Sir_Edward ConversationOnTurn,HXX_SirEdward_impatient,16',
            'give-unit-attribute Marcos ConversationOnDamage,HXX_Marcos_damage']
        commands = {name + '.' + t.get('type'): [c.text.strip() for c in t.findall('commands')]
                    for name in LEVELS for t in nodes[name].findall('triggers')}
        assert commands == {
            'Level09a.on-exit': ['lock-level *', 'goto Level09b'],
            'Level09b.on-exit': ['goto Level10'],
            'Level10.on-init': expected_init,
            'Level10.on-win': ['give-unit-experience * 50', 'goto Level11'],
            'Level10.on-lose': ['goto ${defeat-level-name}'],
            'Level10.on-battle-task-1': ['give-item QualityArmorItem'],
            'Level10.on-battle-task-2': ['give-gold 200'],
            'Level11.on-exit': ['unlock-achievement WolfsProblemAchievement', 'give-unit footman Jacob',
                'give-unit-attribute Jacob Loyal', 'give-unit-experience Jacob 278', 'goto-world-map']}
        conditions = {name + '.' + t.get('type'): t.get('condition') for name in LEVELS
                      for t in nodes[name].findall('triggers') if t.get('condition')}
        assert conditions == {
            'Level10.on-battle-task-1': "(${battle-enemy-race-Wolves-count}=='0')AND(${battle-turn-number}LESS_EQUAL_10)",
            'Level10.on-battle-task-2': "(${battle-over}=='true')AND(${battle-ally-dead-count}=='0')"}
        assert not any(c.get('condition') for name in LEVELS for c in nodes[name].iter('commands'))
        for command in expected_init:
            group = command.split(',')[1]
            assert any(k.startswith(group + '.') for k in translations['humancampaign-conversations'])
        assert 'LevelDefeat.text' in translations['humancampaign']
        assert nodes['Level10'].findtext('board-file') == 'H03_Wolf_Problem.brd'
        assert nodes['Level10'].findtext('board-team') == 'Edward'
        raw = archive.read('com/aof/resource/board/H03_Wolf_Problem.brd')
        assert raw.startswith(b'BAT-ZIP-')
        payload = zlib.decompress(raw[8:])
        assert payload.startswith(bytes.fromhex('aced0005'))
        found = {}
        all_groups = {k.split('.conversations.')[0] for k in sources['humancampaign-conversations'] if '.conversations.' in k}
        for group in sorted(all_groups):
            encoded = group.encode('ascii')
            count = payload.count(b'\x74' + len(encoded).to_bytes(2, 'big') + encoded)
            if count:
                found[group] = count
        assert found == {GROUP: 1}
    report = {'content_entries': counts, 'total_added_content_entries': 19,
              'excluded_internal_xml_fields': excluded, 'dialogue_flags_preserved': flags,
              'reviewed_commands': commands, 'reviewed_conditions': conditions,
              'serialized_board_references': found, 'optional_location_checked': True,
              'text_free_shop_inventory_checked': True,
              'limits': ['Deadline includes turn ten by script; reward triggers not runtime-tested.',
                        'Dynamic defeat variable remains unchanged; LevelDefeat already translated.',
                        'Seven HXX init dependencies already translated; init references do not establish character availability.',
                        'Recruitment and in-game layout untested.']}
    (ROOT / 'inspection/human-batch3-xml-validation.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print('PASS: 19 new entries; complete Wolf branch, shop, two tasks, recruitment and H03 dialogue.')


if __name__ == '__main__':
    main()
