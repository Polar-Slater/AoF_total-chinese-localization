"""Audit Ratmen Dark Castle arrival, hub and capture commissions and all directly linked dialogue."""
import argparse, contextlib, hashlib, io, json, re, runpy, zlib
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile
from check_human_complete import extract, normalize

ROOT = Path(__file__).resolve().parents[1]
LEVELS = ['LevelDarkCastle01a', 'LevelDarkCastle01b', 'LevelDarkCastle01c', 'LevelDarkCastle01d', 'LevelDarkCastle01e', 'LevelDarkCastle02', 'LevelDarkCastle03a', 'LevelDarkCastle03b', 'LevelDarkCastle04', 'LevelDarkCastle04b', 'LevelDarkCastle04c', 'LevelDarkCastle05', 'LevelDarkCastle06', 'LevelDarkCastle07', 'LevelDarkCastleCaptureMission01', 'LevelDarkCastleCaptureMission02', 'LevelDarkCastleCaptureMission03', 'LevelDarkCastleCaptureMission04']
GROUPS = ['RXX_DarkCastleDungeons_gain', 'RXX_Indulf_horse']
EXISTING_GROUPS = set()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game', type=Path, required=True)
    args = parser.parse_args()
    with contextlib.redirect_stdout(io.StringIO()):
        build = runpy.run_path(str(ROOT / 'build_translation.py'))
    read = build['read_properties']
    sources, zh, hashes = {}, {}, {}
    with ZipFile(args.game / 'data/aof5-ratmen.zip') as archive:
        for stem in ['ratmencampaign', 'ratmencampaign-conversations']:
            path = ROOT / f'source/aof5-ratmen/{stem}-en.properties'
            assert path.read_bytes() == archive.read('com/aof/resource/text/i18n/' + path.name)
            hashes[path.name] = hashlib.sha256(path.read_bytes()).hexdigest()
            sources[stem] = read(path, 'cp1252')
            zh[stem] = read(ROOT / f'translation/{stem}-zh.properties')
        root = ET.fromstring(archive.read('com/aof/resource/campaign/ratmencampaign.xml'))
        nodes = {n.get('name'): n for n in root.findall('levels')}
        images, flags, excluded, counts, dialogues, commands, triggers, boards = [], [], {}, {}, {}, {}, {}, {}
        all_groups = {k.split('.')[0] for k in sources['ratmencampaign-conversations'] if '.' in k}
        for name in LEVELS:
            node = nodes[name]
            values = extract(node, name, images, flags)
            keys = {k for k in sources['ratmencampaign'] if k.startswith(name + '.')}
            assert keys <= values.keys(), name
            excluded.update({k: v for k, v in values.items() if k not in keys})
            for key in keys:
                assert normalize(values[key]) == normalize(sources['ratmencampaign'][key]), key
                assert key in zh['ratmencampaign'], key
                if key.endswith('.location.name'):
                    assert '(' + sources['ratmencampaign'][key] + ')' in zh['ratmencampaign'][key]
            counts[name] = len(keys)
            for t in node.findall('triggers'):
                key = name + '.' + t.get('type')
                commands[key] = [dict(command=c.text.strip(), condition=c.get('condition')) for c in t.findall('commands')]
                triggers[key] = dict(t.attrib, commands=commands[key])
            board = node.findtext('board-file')
            if board:
                raw = archive.read('com/aof/resource/board/' + board)
                assert raw.startswith(b'BAT-ZIP-')
                data = zlib.decompress(raw[8:])
                assert data.startswith(bytes.fromhex('aced0005'))
                occurrences = {g: data.count(b'\x74' + len(g).to_bytes(2, 'big') + g.encode()) for g in all_groups}
                boards[board] = {g: n for g, n in occurrences.items() if n}
                assert set(boards[board]) <= set(GROUPS)
        assert sum(counts.values()) == 250 and not excluded
        for group in GROUPS:
            node = ET.fromstring(archive.read('com/aof/resource/conversation/' + group + '.xml'))
            values = extract(node, group, images, flags)
            assert values.keys() == {k for k in sources['ratmencampaign-conversations'] if k.startswith(group + '.')}
            for key, value in values.items():
                assert normalize(value) == normalize(sources['ratmencampaign-conversations'][key]), key
                assert key in zh['ratmencampaign-conversations']
            dialogues[group] = len(values)
            assert not node.findall('.//commands') and not node.findall('.//trigger-ref')
        assert sum(dialogues.values()) == 4
        assert sum(n for g, n in dialogues.items() if g not in EXISTING_GROUPS) == 4
        assert images == ['LevelDarkCastle01d.conversations.4', 'RXX_Indulf_horse.conversations.0'] and not flags
        refs, follow, dynamic = {}, {}, {}
        for key, items in commands.items():
            for item in items:
                c = item['command']
                for group in re.findall(r'(?:ConversationOn[A-Za-z]+,|play-conversation\s+)([A-Za-z0-9_]+)', c):
                    assert group in GROUPS, (key, group)
                    refs.setdefault(group, []).append(key)
                for dest in re.findall(r'(?:goto|unlock-level)\s+(Level[A-Za-z0-9_]+)', c):
                    assert dest in nodes, dest
                    if dest not in LEVELS:
                        follow.setdefault(dest, []).append(key)
                if c.startswith('goto ${'):
                    dynamic.setdefault(key, []).append(c)
        assert set(GROUPS) == set(refs) | {g for b in boards.values() for g in b}
        def cmds(key):
            return [c['command'] for c in commands[key]]
        p = 'LevelDarkCastle'
        assert cmds(p + '01a.on-exit') == ['lock-level *', 'goto ' + p + '01b']
        assert cmds(p + '01b.on-exit') == ['goto ' + p + '01c']
        assert cmds(p + '01c.on-select-1') == ['goto ' + p + '01e']
        assert cmds(p + '01c.on-select-2') == ['unlock-level ' + p + '01d', 'goto-world-map']
        assert cmds(p + '01d.on-select-1') == ['lock-level *', 'goto ' + p + '01e']
        assert cmds(p + '01d.on-select-2') == ['goto-world-map']
        assert cmds(p + '01e.on-exit') == ['upgrade-unit [+Hero]Indulf blackknight',
            'unlock-achievement BlackStallionAchievement', 'unlock-level ' + p + '02', 'goto ' + p + '02']
        horse = triggers[p + '02.on-day']
        assert horse['condition'] == "${hero-Indulf-type}=='blackknight'" and horse['executions-limit'] == '1'
        assert cmds(p + '02.on-day') == ['play-conversation RXX_Indulf_horse']
        assert cmds(p + '02.on-select-1') == ['goto-world-map']
        assert cmds(p + '02.on-select-2') == ['goto ' + p + '03a']
        assert triggers[p + '02.on-select-3']['condition'] == "(${ratmencampaign-darkcastle-recruitment-unlocked}!='yes')AND(${ratmen-campaign-darkcastle-missions-counter}GREATER_THAN_2)"
        assert cmds(p + '02.on-select-3') == ['goto ' + p + '06']
        assert triggers[p + '02.on-select-4']['condition'] == "${ratmencampaign-darkcastle-recruitment-unlocked}=='yes'"
        assert cmds(p + '02.on-select-4') == ['goto ' + p + '03b']
        for suffix in ['03a','03b','07']:
            assert cmds(p + suffix + '.on-exit') == ['goto ' + p + '02']
        assert {u.get('type') for u in nodes[p + '03b'].findall('units')} == {'banshee','darkacolyte','necromancer','bonegolem'}
        assert cmds(p + '04.on-select-1') == ['goto ' + p + '02']
        garden_condition = "(${ratmen-campaign-darkcastle-capture-state}=='9')AND(${ratmen-campaign-darkcastle-vampirehydra-seen}!='yes')"
        assert commands[p + '04.on-select-2'] == [
            dict(command='goto ' + p + '04c', condition=garden_condition),
            dict(command='goto ' + p + '04b', condition=None)]
        assert cmds(p + '04b.on-exit') == ['goto ' + p + '04']
        assert cmds(p + '04c.on-exit') == ['set-val ratmen-campaign-darkcastle-vampirehydra-seen yes', 'goto ' + p + '04']
        assert triggers[p + '05.on-init']['executions-limit'] == '1'
        assert cmds(p + '05.on-init') == ['play-conversation RXX_DarkCastleDungeons_gain','give-items-direct RubyItem']
        assert cmds(p + '05.on-exit') == ['goto ' + p + '02']
        assert cmds(p + '06.on-exit') == ['set-val ratmencampaign-darkcastle-recruitment-unlocked yes',
            'unlock-level LevelDarkCastleLexaHoneymoon01a','ask-for-review','goto ' + p + '02']
        assert triggers[p + '02.on-select-10']['condition'] == '${ratmen-campaign-darkcastle-missions-counter}GREATER_EQUAL_1'
        assert cmds(p + '02.on-select-10') == ['goto ' + p + 'CaptureMission01']
        assert cmds(p + 'CaptureMission01.on-exit') == ['set-val ratmen-campaign-darkcastle-capture-state 1','goto ' + p + '02']
        capture_callbacks = {}
        for index, race in [(12,'Insectoids'),(13,'Trolls'),(14,'Hydras')]:
            state = str(index - 11); nextnode = p + 'CaptureMission0' + str(index - 10)
            assert triggers[p + f'02.on-select-{index}']['condition'] == "(${ratmen-campaign-darkcastle-capture-state}=='" + state + "')"
            assert cmds(p + f'02.on-select-{index}') == [f'select-unit-manual {race} */on-function-{index}']
            callback = commands[p + f'02.on-function-{index}']
            assert callback == [
                dict(command='remove-units-but-heroes ${selected-unit-id} true',condition="${selected-unit-id}!=''"),
                dict(command='goto ' + nextnode,condition="${selected-unit-id}!=''"),
                dict(command='goto *',condition=None)]
            capture_callbacks[race] = callback
        assert cmds(p + 'CaptureMission02.on-exit') == ['give-items-direct SilverBarItem SilverBarItem',
            'set-val ratmen-campaign-darkcastle-capture-state 2','goto-world-map']
        assert cmds(p + 'CaptureMission03.on-exit') == ['give-items-direct GoldBarItem GoldBarItem',
            'set-val ratmen-campaign-darkcastle-capture-state 3','goto-world-map']
        assert cmds(p + 'CaptureMission04.on-exit') == ['give-items-direct DiamondItem',
            'set-val ratmen-campaign-darkcastle-capture-state 9',
            'set-val ratmen-campaign-darkcastle-missions-counter (parseInt(${ratmen-campaign-darkcastle-missions-counter})||0)+1',
            'goto-world-map']
        for index, target, condition in [
            (21,'ForestThinning01a',None),(22,'ClothesTrader01a',None),(23,'KingsRansom01a',None),
            (24,'DwarfPoison01a','${ratmen-campaign-darkcastle-missions-counter}GREATER_EQUAL_1'),
            (25,'GoldmineTakeover01a','${ratmen-campaign-darkcastle-missions-counter}GREATER_EQUAL_2'),
            (26,'SpecialDelivery01a','${ratmen-campaign-darkcastle-missions-counter}GREATER_EQUAL_3')]:
            assert cmds(p + f'02.on-select-{index}') == ['goto ' + p + target]
            assert triggers[p + f'02.on-select-{index}'].get('condition') == condition
        for index, dest in [(30,'04'),(31,'05'),(32,'07')]:
            assert cmds(p + f'02.on-select-{index}') == ['goto ' + p + dest]
        assert triggers[p + '02.on-select-40']['condition'] == "${debug}=='true'"
        assert cmds(p + '02.on-select-40') == ['give-unit insectoid','give-unit troll','give-unit hydra','goto *']
        choices = {k: v for k, v in triggers.items() if '.on-select-' in k}
        tasks = {k: v for k, v in triggers.items() if '.on-battle-task-' in k}
        assert len(choices) == 24 and not tasks and not boards and not dynamic
        scope = build['campaign_coverage']['ratmencampaign']
        assert {n for n,c in counts.items() if c} <= set(scope['levels']) and set(GROUPS) <= set(scope['conversation_families'])
        assert not {'LevelDarkCastle03a','LevelDarkCastle03b'} & set(scope['levels'])
        assert scope['separate_expansion_resources'] == ['quickfemaleassassindlc', 'machinewardlc']
        assert len(zh['ratmencampaign']) - 2 == 1419 and len(zh['ratmencampaign-conversations']) - 2 == 449
        assert set(follow) == {p + s for s in ['ForestThinning01a','ClothesTrader01a','KingsRansom01a',
            'DwarfPoison01a','GoldmineTakeover01a','SpecialDelivery01a','LexaHoneymoon01a']}
        predecessor = 'LevelDarkCastle01'
        assert 'unlock-level ' + p + '01a' in [c.text.strip() for c in nodes[predecessor].findall('triggers/commands')]
        report = dict(source_sha256=hashes, level_counts=counts, dialogue_counts=dialogues,
            commands=commands, triggers=triggers, choices=choices, battle_tasks=tasks,
            capture_callbacks=capture_callbacks, excluded_internal_fields=excluded, images=images, flags=flags,
            board_dialogue_name_occurrences=boards, explicit_dialogue_references=refs,
            follow_up_destinations=follow, predecessor_unlock=predecessor,
            new_content_entries=254, translated_main_campaign_entries=1868, source_main_campaign_entries=3710,
            separate_expansion_level_entries=616, installed=False, in_game_test=False,
            limits=['Seven separate follow-up mission destinations are validated as nodes, not included as translated story.',
                    'Capture hand-ins select one unit by race; empty selections return to the current hub without progressing.',
                    'Narrative plurals do not change the single-unit selection commands.',
                    'Recruit Necromancers menu leads to a shop offering four unit types; original menu scope is preserved.',
                    'ask-for-review is unchanged; dynamic review-dialogue resolution is not established here.',
                    'Static commands do not establish runtime unit upgrades, capture, rewards or layout.'])
        (ROOT / 'inspection/ratmen-batch7-xml-validation.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print(json.dumps(dict(new_entries=254, nodes=18, content_nodes=16, new_dialogue_groups=2,
            choices=24, capture_callbacks=3, image_only_indices=2, follow_up_nodes=7, status='PASS')))


if __name__ == '__main__':
    main()
