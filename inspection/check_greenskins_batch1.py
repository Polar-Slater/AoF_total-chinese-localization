"""Check The Horde opening, first three battles and the linked chess defeat route."""
import argparse
import contextlib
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
LEVELS = ['LevelVillage01', 'LevelVillage02', 'LevelCaravan01a', 'LevelCaravan01b',
          'LevelCaravan03', 'LevelCaravan04', 'LevelUndeadNight01', 'LevelUndeadNight02b',
          'LevelUndeadNight03', 'LevelSecretChessboard01', 'LevelDefeat']
EMPTY = ['LevelCaravan02', 'LevelCaravan05', 'LevelUndeadNight02a', 'LevelUndeadNight04', 'LevelSecretChessboard02']
GROUPS = ['G01_Katzok_death', 'G01_Goblin_death', 'G01_Monk_damage', 'G01_Peasant_panic',
          'G01_Pig_death', 'G02_Knight_death', 'G02_TreasureChest_death', 'G03_Abomination_damage',
          'G03_Skeleton_damage', 'G03_Zombie_damage', 'GXX_Katzok_impatient']
INTERNAL = {n + '.text' for n in ['LevelVillage02', 'LevelCaravan03', 'LevelUndeadNight02b', 'LevelSecretChessboard02']}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game', type=Path, required=True)
    args = parser.parse_args()
    with contextlib.redirect_stdout(io.StringIO()):
        build = runpy.run_path(str(ROOT / 'build_translation.py'))
    read = build['read_properties']
    source, zh = {}, {}
    with ZipFile(args.game / 'data/aof2-greenskins.zip') as archive:
        for suffix in ['', '-conversations']:
            stem = 'greenskinscampaign' + suffix
            path = ROOT / f'source/aof2-greenskins/{stem}-en.properties'
            assert path.read_bytes() == archive.read('com/aof/resource/text/i18n/' + path.name), ('Stale source', stem)
            source[stem] = read(path, 'cp1252')
            zh[stem] = read(ROOT / f'translation/{stem}-zh.properties')
        campaign = ET.fromstring(archive.read('com/aof/resource/campaign/greenskinscampaign.xml'))
        assert campaign.findtext('start-level') == 'LevelVillage01'
        nodes = {n.get('name'): n for n in campaign.findall('levels')}
        for k in ['title', 'description']:
            assert normalize(campaign.findtext(k)) == normalize(source['greenskinscampaign'][k])
        counts, commands, exclusions, images, flags = {}, {}, set(), [], []
        for name in LEVELS + EMPTY:
            node = nodes[name]
            values = extract(node, name, images, flags)
            expected = {k for k in source['greenskinscampaign'] if k.startswith(name + '.')}
            extra = values.keys() - expected
            assert extra <= INTERNAL, ('Undeclared XML field', name, extra)
            exclusions.update(extra)
            assert values.keys() - extra == expected
            for k in expected:
                assert normalize(values[k]) == normalize(source['greenskinscampaign'][k]), k
                assert k in zh['greenskinscampaign']
                if k.endswith('.location.name'):
                    assert '(' + source['greenskinscampaign'][k] + ')' in zh['greenskinscampaign'][k]
            counts[name] = len(expected)
            if name in EMPTY:
                assert not expected
                assert node.get('type') == ('battle' if name == 'LevelSecretChessboard02' else 'shop')
            for trigger in node.findall('triggers'):
                key = name + '.' + trigger.get('type')
                assert trigger.get('condition') is None
                assert all(c.get('condition') is None for c in trigger.findall('commands'))
                commands[key] = [c.text.strip() for c in trigger.findall('commands')]
        assert exclusions == INTERNAL
        dialogue_counts = {}
        for group in GROUPS:
            node = ET.fromstring(archive.read('com/aof/resource/conversation/' + group + '.xml'))
            assert not node.findall('.//commands')
            values = extract(node, group, images, flags)
            assert values.keys() == {k for k in source['greenskinscampaign-conversations'] if k.startswith(group + '.')}
            for k, v in values.items():
                assert normalize(v) == normalize(source['greenskinscampaign-conversations'][k]), k
                assert k in zh['greenskinscampaign-conversations']
            dialogue_counts[group] = len(values)
        all_groups = {k.split('.')[0] for k in source['greenskinscampaign-conversations'] if '.conversations.' in k}
        boards = {}
        expected_boards = {
            'G01_Harvest_Festival.brd': {'G01_Peasant_panic': 4, 'G01_Monk_damage': 1, 'G01_Pig_death': 6},
            'G02_Caravan_Ambush.brd': {'G02_Knight_death': 1, 'G02_TreasureChest_death': 1},
            'G03_Night_Terrors.brd': {'G03_Skeleton_damage': 1, 'G03_Zombie_damage': 2, 'G03_Abomination_damage': 1},
            'G18S_Vasa_III.brd': {}}
        for board, expected in expected_boards.items():
            raw = archive.read('com/aof/resource/board/' + board)
            assert raw.startswith(b'BAT-ZIP-')
            data = zlib.decompress(raw[8:])
            assert data.startswith(bytes.fromhex('aced0005'))
            counts_by_name = {g: data.count(b'\x74' + len(g).to_bytes(2, 'big') + g.encode('ascii')) for g in all_groups}
            found = {g: count for g, count in counts_by_name.items() if count}
            assert found == expected, (board, found)
            boards[board] = found
        available = {k.split('.conversations.')[0] for values in build['runtime_values'].values() for k in values if '.conversations.' in k}
        explicit = {}
        for key, cmds in commands.items():
            for cmd in cmds:
                for group in re.findall(r'(?:ConversationOn[A-Za-z]+,|play-conversation\s+)([A-Za-z0-9_]+)', cmd):
                    assert group in available, (key, group)
                    explicit.setdefault(group, []).append(key)
        assert set(GROUPS) <= set(explicit) | {g for values in boards.values() for g in values}
        normal = commands['LevelVillage01.on-select-1']
        skip = commands['LevelVillage01.on-select-2']
        common = ['set-val tutorial yes', 'give-unit orc Katzok true', 'give-unit-attribute Katzok Hero,1', 'give-unit-attribute Katzok Strong', 'give-unit-attribute Katzok Savage']
        assert normal == common + ['give-unit-attribute Katzok Regular true', 'give-unit-attribute Katzok QualityAxeItem true', 'give-unit-attribute Katzok DisableCapture', 'give-unit-experience-direct * 104', 'give-unit-attribute Katzok ConversationOnDeath,G01_Katzok_death', 'give-unit orc', 'give-unit orc', 'give-unit orc', 'give-unit goblincatcher', 'give-unit goblincatcher', 'give-unit goblinarcher', 'give-unit-attribute goblincatcher ConversationOnDeath,G01_Goblin_death', 'give-unit-attribute goblinarcher ConversationOnDeath,G01_Goblin_death', 'unlock-level LevelVillage02', 'goto-world-map']
        assert skip == common + ['give-unit-attribute Katzok Veteran true', 'give-unit-attribute Katzok QualityAxeItem true', 'give-unit-attribute Katzok AmuletOfLifeItem true', 'give-unit-experience-direct * 147', 'give-regular orc', 'give-regular orc', 'give-regular goblincatcher', 'give-regular goblinarcher', 'give-unit-experience-direct * 100', 'give-gold 2100 true', 'unlock-level LevelClan01', 'goto-world-map']
        expected_routes = {
            'LevelVillage02.on-win': ['lock-level *', 'give-unit-experience * 50', 'give-gold 500', 'goto LevelCaravan01a'],
            'LevelVillage02.on-lose': ['unlock-achievement BattleLostAchievement', 'lock-level *', 'goto LevelSecretChessboard01'],
            'LevelCaravan01a.on-exit': ['unlock-level LevelCaravan01b', 'goto-world-map'],
            'LevelCaravan01b.on-exit': ['lock-level *', 'goto LevelCaravan02'],
            'LevelCaravan02.on-exit': ['goto LevelCaravan03'],
            'LevelCaravan03.on-win': ['give-unit-experience * 50', 'give-gold 500', 'goto LevelCaravan04'],
            'LevelCaravan04.on-exit': ['give-unit-attribute Katzok AmuletOfLifeItem', 'unlock-level LevelUndeadNight01', 'goto-world-map'],
            'LevelCaravan05.on-exit': ['goto LevelUndeadNight01'],
            'LevelUndeadNight01.on-exit': ['lock-level *', 'goto LevelUndeadNight02a'],
            'LevelUndeadNight02a.on-exit': ['goto LevelUndeadNight02b'],
            'LevelUndeadNight02b.on-win': ['give-unit-experience * 100', 'give-gold 300', 'goto LevelUndeadNight03'],
            'LevelUndeadNight03.on-exit': ['unlock-level LevelClan01', 'goto-world-map'],
            'LevelUndeadNight04.on-exit': ['goto LevelClan01'],
            'LevelSecretChessboard02.on-win': ['remove-units * false', 'goto LevelVillage01'],
            'LevelSecretChessboard02.on-lose': ['remove-units * false', 'goto LevelVillage01'],
            'LevelDefeat.on-init': ['play-conversation SXX_Defeat_difficulty'],
            'LevelDefeat.on-exit': ['unlock-achievement BattleLostAchievement', 'end-game']}
        for n in ['LevelVillage02', 'LevelCaravan03']:
            expected_routes[n + '.on-init'] = ['give-unit-attribute Katzok ConversationOnTurn,GXX_Katzok_impatient,10']
        for n in ['LevelCaravan03', 'LevelUndeadNight02b']:
            expected_routes[n + '.on-lose'] = ['goto ${defeat-level-name}']
        for k, v in expected_routes.items():
            assert commands[k] == v, ('Changed route', k)
        chess = commands['LevelSecretChessboard01.on-exit']
        assert chess == ['remove-units *', 'give-hero paladin King true', 'give-unit oracle Queen true'] + ['give-unit knight Knight true'] * 2 + ['give-unit ballista Rook true'] * 2 + ['give-unit pikeman Pawn true'] * 8 + ['give-unit highpriest Bishop true'] * 2 + ['unlock-achievement ChessMasterAchievement', 'goto LevelSecretChessboard02']
        assert len(commands) == len(expected_routes) + 3
    report = {'level_counts': counts, 'title_and_description_entries': 2, 'dialogue_counts': dialogue_counts,
              'content_entries': 102, 'source_content_entries': 624, 'commands': commands,
              'excluded_internal_fields': sorted(exclusions), 'source_only_keys': [],
              'images': images, 'flags': flags, 'board_dialogue_name_occurrences': boards,
              'explicit_dialogue_references': explicit, 'installed': False, 'in_game_test': False,
              'limits': ['Chess story promises release on victory but both outcomes return to the opening; source story retained.',
                         'Dynamic defeat destinations and runtime trigger behavior are unverified.',
                         'Scope counts source resource entries, not words or whole-game progress.']}
    (ROOT / 'inspection/greenskins-batch1-xml-validation.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'entries': 102, 'source_entries': 624, 'xml_nodes': len(counts), 'dialogue_groups': len(dialogue_counts), 'boards': len(boards), 'images': images, 'flags': flags}, ensure_ascii=False))

if __name__ == '__main__':
    main()
