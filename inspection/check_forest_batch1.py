"""Validate the Forest opening, arena routes and linked dialogue against local game files."""
import argparse
import contextlib
import hashlib
import io
import json
from pathlib import Path
import re
import runpy
import xml.etree.ElementTree as ET
from zipfile import ZipFile
import zlib
from check_human_complete import extract, normalize

ROOT = Path(__file__).resolve().parents[1]
LEVELS = ['LevelForest01', 'LevelForest02', 'LevelForest03'] + [f'LevelArena{i:02}' for i in range(1, 9)] + ['LevelEscape01', 'LevelDefeatArena']
GROUPS = '''F01_Dryad_damage F01_Footman_panic F01_Knight_damage F01_WaspNest_damage
F02_BalvarOrNairiOrHydra_death F02_Balvar_damage F02_Balvar_panic F02_Barbarian_death
FXX_Balvar_panic FXX_Slurpy_death FXX_Ted_death'''.split()
INTERNAL = {n + '.text' for n in ['LevelForest02', 'LevelArena02', 'LevelArena04', 'LevelArena08']}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game', type=Path, required=True)
    args = parser.parse_args()
    with contextlib.redirect_stdout(io.StringIO()):
        build = runpy.run_path(str(ROOT / 'build_translation.py'))
    read = build['read_properties']
    source, zh, hashes = {}, {}, {}
    with ZipFile(args.game / 'data/aof3-forest.zip') as archive:
        for stem in ['forestcampaign', 'forestcampaign-conversations']:
            p = ROOT / f'source/aof3-forest/{stem}-en.properties'
            assert p.read_bytes() == archive.read('com/aof/resource/text/i18n/' + p.name), stem
            hashes[p.name] = hashlib.sha256(p.read_bytes()).hexdigest()
            source[stem] = read(p, 'cp1252')
            zh[stem] = read(ROOT / f'translation/{stem}-zh.properties')
        root = ET.fromstring(archive.read('com/aof/resource/campaign/forestcampaign.xml'))
        nodes = {n.get('name'): n for n in root.findall('levels')}
        images, flags, counts, excluded = [], [], {}, set()
        commands, trigger_attributes = {}, {}
        for field in ['title', 'description']:
            assert normalize(root.findtext(field)) == normalize(source['forestcampaign'][field])
        for name in LEVELS:
            node = nodes[name]
            values = extract(node, name, images, flags)
            keys = {k for k in source['forestcampaign'] if k.startswith(name + '.')}
            excluded.update(values.keys() - keys)
            assert keys <= values.keys()
            for key in keys:
                assert key in zh['forestcampaign']
                assert normalize(values[key]) == normalize(source['forestcampaign'][key]), key
                if key.endswith('.location.name'):
                    assert '(' + source['forestcampaign'][key] + ')' in zh['forestcampaign'][key]
            counts[name] = len(keys)
            for trigger in node.findall('triggers'):
                key = name + '.' + trigger.get('type')
                commands[key] = [{'command': c.text.strip(), 'condition': c.get('condition')} for c in trigger.findall('commands')]
                trigger_attributes[key] = dict(trigger.attrib)
        assert excluded == INTERNAL
        assert sum(counts.values()) + 2 == 113
        assert len(source['forestcampaign']) - 2 == 1266
        assert len(source['forestcampaign-conversations']) - 2 == 820
        dialogue_counts = {}
        for group in GROUPS:
            node = ET.fromstring(archive.read('com/aof/resource/conversation/' + group + '.xml'))
            assert not node.findall('.//commands') and not node.findall('.//trigger-ref')
            values = extract(node, group, images, flags)
            assert values.keys() == {k for k in source['forestcampaign-conversations'] if k.startswith(group + '.')}
            for key, value in values.items():
                assert normalize(value) == normalize(source['forestcampaign-conversations'][key]), key
                assert key in zh['forestcampaign-conversations']
            dialogue_counts[group] = len(values)
        assert sum(dialogue_counts.values()) == 52
        all_groups = {k.split('.')[0] for k in source['forestcampaign-conversations'] if '.' in k}
        boards = {}
        expected_boards = {
            'F01_Dryads_Forest.brd': {'F01_WaspNest_damage': 3, 'F01_Footman_panic': 3, 'F01_Knight_damage': 1},
            'F02_Arena_I.brd': {}, 'F02_Arena_II.brd': {'F02_Barbarian_death': 2},
            'F02_Arena_III.brd': {'F02_BalvarOrNairiOrHydra_death': 1}}
        for name in LEVELS:
            board = nodes[name].findtext('board-file')
            if not board or board in boards:
                continue
            raw = archive.read('com/aof/resource/board/' + board)
            assert raw.startswith(b'BAT-ZIP-')
            data = zlib.decompress(raw[8:])
            assert data.startswith(bytes.fromhex('aced0005'))
            found = {g: data.count(b'\x74' + len(g).to_bytes(2, 'big') + g.encode('ascii')) for g in all_groups}
            boards[board] = {g: n for g, n in found.items() if n}
            assert set(boards[board]) <= set(GROUPS)
        assert boards == expected_boards
        explicit = {}
        available = {k.split('.conversations.')[0] for v in build['runtime_values'].values() for k in v if '.conversations.' in k}
        for key, values in commands.items():
            for value in values:
                for group in re.findall(r'(?:ConversationOn[A-Za-z]+,|play-conversation\s+)([A-Za-z0-9_]+)', value['command']):
                    assert group in available, (key, group)
                    explicit.setdefault(group, []).append(key)
        assert set(GROUPS) <= set(explicit) | {g for v in boards.values() for g in v}

        def cmds(key):
            return [v['command'] for v in commands[key]]

        normal, skip = cmds('LevelForest01.on-select-1'), cmds('LevelForest01.on-select-2')
        assert normal[0] == 'set-val tutorial yes'
        assert 'give-regular dryadsorceress Karli true' in normal
        assert normal[-2:] == ['unlock-level LevelForest02', 'goto-world-map']
        assert 'give-unit drider Balvar true' in skip and 'give-unit dryad Nairi true' in skip
        assert skip[-3:] == ['give-gold 1500 true', 'unlock-level LevelPlains01', 'goto-world-map']
        assert cmds('LevelForest02.on-win')[-1] == cmds('LevelForest02.on-lose')[-1] == 'goto LevelForest03'
        assert cmds('LevelForest03.on-exit') == ['goto LevelArena01']
        assert cmds('LevelArena01.on-exit')[0] == 'remove-units * false'
        assert 'give-unit drider Balvar true' in cmds('LevelArena01.on-exit')
        assert 'give-unit dryad Nairi true' in cmds('LevelArena01.on-exit')
        routes = {
            'LevelArena02.on-win': ['unlock-level LevelArena03', 'goto-world-map'],
            'LevelArena02.on-lose': ['goto LevelDefeatArena'],
            'LevelArena03.on-select-1': ['lock-level *', 'goto LevelArena04'],
            'LevelArena03.on-select-2': ['lock-level *', 'goto LevelEscape01'],
            'LevelArena04.on-win': ['goto LevelArena05'],
            'LevelArena04.on-lose': ['goto LevelDefeatArena'],
            'LevelArena05.on-exit': ['goto LevelArena06'],
            'LevelArena06.on-select-1': ['goto LevelArena07'],
            'LevelArena06.on-select-2': ['goto LevelEscape01'],
            'LevelArena08.on-win': ['goto LevelEscape01'],
            'LevelArena08.on-lose': ['goto LevelEscape01'],
            'LevelEscape01.on-exit': ['unlock-level LevelEscape02', 'goto-world-map'],
            'LevelDefeatArena.on-exit': ['unlock-achievement BattleLostAchievement', 'end-game']}
        for key, expected in routes.items():
            assert cmds(key) == expected, key
        assert 'give-unit-attribute Balvar ConversationOnPanic,F02_Balvar_panic' in cmds('LevelArena07.on-exit')
        assert 'give-unit-attribute Balvar ConversationOnPanic,FXX_Balvar_panic' in cmds('LevelArena08.on-init')
        report = {'source_sha256': hashes, 'level_counts': counts, 'title_and_description_entries': 2,
                  'dialogue_counts': dialogue_counts, 'content_entries': 165, 'source_content_entries': 2086,
                  'commands': commands, 'trigger_attributes': trigger_attributes,
                  'excluded_internal_fields': sorted(excluded), 'source_only_keys': [], 'images': images, 'flags': flags,
                  'board_dialogue_name_occurrences': boards, 'explicit_dialogue_references': explicit,
                  'not_in_this_batch': ['LevelPlains01 skip-introduction destination', 'LevelEscape02 and subsequent sewer branches',
                                        'Later arena-return content and its additional F02 groups', 'Expansion gateway labels'],
                  'limits': ['Two panic conversation attributes are assigned in sequence; replacement/stacking is untested.',
                             'Ted and Slurpy receive conditional-by-unit-presence commands; this batch does not establish their recruitment or appearance.',
                             'Both Hydra battle outcomes lead to escape; the generic army-restoration hint is retained without runtime verification.',
                             'Source entry counts and serialized names do not establish whole-game completion or runtime behavior.'],
                  'installed': False, 'in_game_test': False}
    (ROOT / 'inspection/forest-batch1-xml-validation.json').write_bytes((json.dumps(report, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
    print(json.dumps({'entries': 165, 'source_entries': 2086, 'level_groups': len(LEVELS), 'dialogue_groups': len(GROUPS),
                      'boards': len(boards), 'board_name_occurrences': sum(sum(v.values()) for v in boards.values()),
                      'choices': sum('.on-select-' in k for k in commands), 'images': images, 'flags': flags}, ensure_ascii=False))


if __name__ == '__main__':
    main()
