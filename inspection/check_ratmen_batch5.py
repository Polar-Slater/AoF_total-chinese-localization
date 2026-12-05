"""Audit Ratmen harpy-nest mission and all directly linked dialogue."""
import argparse, contextlib, hashlib, io, json, re, runpy, zlib
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile
from check_human_complete import extract, normalize

ROOT = Path(__file__).resolve().parents[1]
LEVELS = [f'LevelSorodonRatmen{mission}01{part}' for mission in ['HarpyNest'] for part in 'abcd']
GROUPS = """R09_BlackSpider_death R09_Harpy_death RXX_Indulf_damage RXX_Indulf_impatient
RXX_Indulf_story RXX_Lexa_damage""".split()
EXISTING_GROUPS = {'RXX_Indulf_damage', 'RXX_Indulf_impatient', 'RXX_Indulf_story', 'RXX_Lexa_damage'}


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
        assert sum(counts.values()) == 62 and len(excluded) == 1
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
        assert sum(dialogues.values()) == 48
        assert sum(n for g, n in dialogues.items() if g not in EXISTING_GROUPS) == 8
        assert not images and not flags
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
        prefix = 'LevelSorodonRatmenHarpyNest01'
        assert cmds(prefix + 'a.on-exit') == ['lock-level *', 'goto ' + prefix + 'b']
        assert cmds(prefix + 'b.on-exit') == ['goto ' + prefix + 'c']
        assert cmds(prefix + 'c.on-init') == ['give-unit-attribute Indulf ConversationOnDamage,RXX_Indulf_damage,3',
            'give-unit-attribute Lexa ConversationOnDamage,RXX_Lexa_damage',
            'give-unit-attribute Indulf ConversationOnTurn,RXX_Indulf_impatient,16']
        assert cmds(prefix + 'c.on-win') == ['goto ' + prefix + 'd']
        assert cmds(prefix + 'c.on-lose') == ['goto ${defeat-level-name}']
        assert cmds(prefix + 'd.on-exit') == ['give-gold 500', 'play-conversation RXX_Indulf_story', 'goto-world-map']
        tasks = {k: v for k, v in triggers.items() if '.on-battle-task-' in k}
        key = prefix + 'c.on-battle-task-1'
        assert tasks[key]['condition'] == "(${battle-enemy-race-Spiders-count}=='0')AND(${battle-turn-number}LESS_EQUAL_8)"
        assert cmds(key) == ['give-items-direct AntidotePotionItem AntidotePotionItem AntidotePotionItem']
        assert zh['ratmencampaign'][prefix + 'c.triggers.on-battle-task-1.text'] == '3瓶解毒剂：在第8回合结束前消灭所有蜘蛛'
        key = prefix + 'c.on-battle-task-2'
        assert tasks[key]['condition'] == "(${battle-over}=='true')AND(${battle-ally-dead-count}=='0')"
        assert cmds(key) == ['give-gold 500']
        assert len(tasks) == 2 and not any('.on-select-' in k for k in triggers)
        scope = build['campaign_coverage']['ratmencampaign']
        assert set(LEVELS) <= set(scope['levels']) and set(GROUPS) <= set(scope['conversation_families'])
        assert scope['separate_expansion_resources'] == ['quickfemaleassassindlc', 'machinewardlc']
        assert len(zh['ratmencampaign']) - 2 == 953 and len(zh['ratmencampaign-conversations']) - 2 == 405
        assert not follow and sum(sum(b.values()) for b in boards.values()) == 2
        predecessor = 'LevelSorodonSewersRatmen03'
        assert 'unlock-level ' + prefix + 'a' in [c.text.strip() for c in nodes[predecessor].findall('triggers/commands')]
        assert nodes[prefix + 'a'].findtext('location/optional') == 'true'
        report = dict(source_sha256=hashes, level_counts=counts, dialogue_counts=dialogues,
            existing_dialogue_groups_rechecked=sorted(EXISTING_GROUPS), commands=commands, triggers=triggers,
            battle_tasks=tasks, excluded_internal_fields=excluded, images=images, flags=flags,
            board_dialogue_name_occurrences=boards, explicit_dialogue_references=refs,
            follow_up_destinations=follow, dynamic_failure_exits=dynamic, predecessor_unlock=predecessor,
            new_content_entries=70, translated_main_campaign_entries=1358, source_main_campaign_entries=3710,
            separate_expansion_level_entries=616, installed=False, in_game_test=False,
            limits=['Spider task counts the Spiders race, not only Black Spider units.',
                    'Conditional 500-gold no-loss task and fixed 500-gold outcome are distinct commands.',
                    'Static conditions and serialized names do not establish runtime triggers, rewards or layout.'])
        (ROOT / 'inspection/ratmen-batch5-xml-validation.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print(json.dumps(dict(new_entries=70, nodes=4, new_dialogue_groups=2, dialogue_groups_checked=6,
            tasks=2, inclusive_deadlines=1, boards=1, serialized_names=2, status='PASS')))


if __name__ == '__main__':
    main()
