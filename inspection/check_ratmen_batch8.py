"""Audit Ratmen forest thinning and clothes trader missions and all directly linked dialogue."""
import argparse, contextlib, hashlib, io, json, re, runpy, zlib
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile
from check_human_complete import extract, normalize

ROOT = Path(__file__).resolve().parents[1]
LEVELS = ['LevelDarkCastleForestThinning01a', 'LevelDarkCastleForestThinning01b', 'LevelDarkCastleForestThinning01c', 'LevelDarkCastleForestThinning01d', 'LevelDarkCastleClothesTrader01a', 'LevelDarkCastleClothesTrader01b', 'LevelDarkCastleClothesTrader01c', 'LevelDarkCastleClothesTrader01d']
GROUPS = ['R15_DryadBlademaster_death', 'R15_Ent_damage', 'R16_Gilvak_damage', 'R16_Gilvak_death', 'R16_Indulf_turn', 'RXX_Indulf_damage2', 'RXX_Indulf_impatient', 'RXX_Lexa_damage2']
EXISTING_GROUPS = {'RXX_Indulf_impatient'}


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
        assert sum(counts.values()) == 87 and len(excluded) == 2
        for key in excluded:
            assert key.endswith('.text') and nodes[key.split('.')[0]].get('type') == 'battle'
        for group in GROUPS:
            node = ET.fromstring(archive.read('com/aof/resource/conversation/' + group + '.xml'))
            values = extract(node, group, images, flags)
            assert values.keys() == {k for k in sources['ratmencampaign-conversations'] if k.startswith(group + '.')}
            for key, value in values.items():
                assert normalize(value) == normalize(sources['ratmencampaign-conversations'][key]), key
                assert key in zh['ratmencampaign-conversations']
            dialogues[group] = len(values)
            assert not node.findall('.//commands') and not node.findall('.//trigger-ref')
        assert sum(dialogues.values()) == 60
        assert sum(n for g, n in dialogues.items() if g not in EXISTING_GROUPS) == 50
        assert not images and flags == ['R15_DryadBlademaster_death.conversations.0.ignore-dead']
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
        counter = 'set-val ratmen-campaign-darkcastle-missions-counter (parseInt(${ratmen-campaign-darkcastle-missions-counter})||0)+1'
        for mission, reward in [('ForestThinning',1000),('ClothesTrader',1200)]:
            p = 'LevelDarkCastle' + mission + '01'
            assert cmds(p + 'a.on-exit') == ['unlock-level ' + p + 'b', 'goto LevelDarkCastle02']
            assert cmds(p + 'b.on-exit') == ['lock-level *', 'goto ' + p + 'c']
            assert cmds(p + 'c.on-win') == ['goto ' + p + 'd']
            assert cmds(p + 'c.on-lose') == ['goto ${defeat-level-name}']
            assert cmds(p + 'd.on-exit') == [f'give-gold {reward}',counter,'goto-world-map']
            assert cmds(p + 'c.on-init')[:2] == [
                'give-unit-attribute Indulf ConversationOnDamage,RXX_Indulf_damage2,3',
                'give-unit-attribute Lexa ConversationOnDamage,RXX_Lexa_damage2']
        assert cmds('LevelDarkCastleForestThinning01c.on-init')[2:] == [
            'give-unit-attribute Indulf ConversationOnTurn,RXX_Indulf_impatient,20']
        assert cmds('LevelDarkCastleClothesTrader01c.on-init')[2:] == [
            'give-unit-attribute Indulf ConversationOnTurn,R16_Indulf_turn,4']
        tasks = {k: v for k, v in triggers.items() if '.on-battle-task-' in k}
        expected = {
            'LevelDarkCastleForestThinning01c.on-battle-task-1': (
                "(${battle-enemy-type-dryadsorceress-count}=='0')AND(${battle-turn-number}LESS_EQUAL_6)",
                'give-items-direct DiamondItem', '钻石：在第6回合结束前消灭哈泽尔'),
            'LevelDarkCastleForestThinning01c.on-battle-task-2': (
                "(${battle-enemy-type-cavebear-count}=='0')AND(${battle-turn-number}LESS_EQUAL_6)",
                'give-gold 1000', '1000金币：在第6回合结束前消灭所有熊'),
            'LevelDarkCastleClothesTrader01c.on-battle-task-1': (
                "(${battle-enemy-type-dwarflord-count}=='0')AND(${battle-turn-number}LESS_EQUAL_5)",
                'give-items-direct MaulOfStrengthItem', '力量重锤：在第5回合结束前消灭吉尔瓦克'),
            'LevelDarkCastleClothesTrader01c.on-battle-task-2': (
                "(${battle-over}=='true')AND(${battle-ally-dead-count}=='0')",
                'give-items-direct GoldBarItem', '金锭：不损失任何单位')}
        assert tasks.keys() == expected.keys()
        for key,(condition,command,text) in expected.items():
            assert tasks[key]['condition'] == condition and cmds(key) == [command]
            level, trigger = key.split('.')
            assert zh['ratmencampaign'][level + '.triggers.' + trigger + '.text'] == text
        assert not any('.on-select-' in k for k in triggers)
        assert boards == {
            'R15_Forest_Cleanse.brd': {'R15_DryadBlademaster_death':1,'R15_Ent_damage':1},
            'R16_Road_Robbers.brd': {'R16_Gilvak_damage':1,'R16_Gilvak_death':1}}
        node = ET.fromstring(archive.read('com/aof/resource/conversation/R15_DryadBlademaster_death.xml'))
        assert node.findall('conversations')[0].findtext('ignore-dead') == 'true'
        scope = build['campaign_coverage']['ratmencampaign']
        assert set(LEVELS) <= set(scope['levels']) and set(GROUPS) <= set(scope['conversation_families'])
        assert scope['separate_expansion_resources'] == ['quickfemaleassassindlc','machinewardlc']
        assert len(zh['ratmencampaign']) - 2 == 1506 and len(zh['ratmencampaign-conversations']) - 2 == 499
        assert set(follow) == {'LevelDarkCastle02'}
        predecessor = 'LevelDarkCastle02'
        for index,mission in [(21,'ForestThinning'),(22,'ClothesTrader')]:
            trigger = next(t for t in nodes[predecessor].findall('triggers') if t.get('type') == f'on-select-{index}')
            assert [c.text.strip() for c in trigger.findall('commands')] == ['goto LevelDarkCastle' + mission + '01a']
            assert trigger.get('executions-limit') == '1'
        report = dict(source_sha256=hashes, level_counts=counts, dialogue_counts=dialogues,
            existing_dialogue_groups_rechecked=sorted(EXISTING_GROUPS), commands=commands, triggers=triggers,
            battle_tasks=tasks, excluded_internal_fields=excluded, images=images, flags=flags,
            board_dialogue_name_occurrences=boards, explicit_dialogue_references=refs,
            follow_up_destinations=follow, dynamic_failure_exits=dynamic, predecessor_unlock=predecessor,
            new_content_entries=137, translated_main_campaign_entries=2005, source_main_campaign_entries=3710,
            separate_expansion_level_entries=616, installed=False, in_game_test=False,
            limits=['Timed task conditions include turns six, six and five respectively.',
                    'Named-target tasks test unit-type counts (dryadsorceress and dwarflord), not name strings; bear task tests cavebear.',
                    'Forest conditional 1000-gold task and fixed 1000-gold result are separate commands.',
                    'Both outcomes increment the mission counter; fixed clothes-trader payment is 1200 gold.',
                    'Static commands, ignore-dead flag and serialized names do not establish runtime triggers, rewards or layout.'])
        (ROOT / 'inspection/ratmen-batch8-xml-validation.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print(json.dumps(dict(new_entries=137, nodes=8, new_dialogue_groups=7, dialogue_groups_checked=8,
            tasks=4, inclusive_deadlines=3, boards=2, serialized_names=4, dialogue_flags=1, status='PASS')))


if __name__ == '__main__':
    main()
