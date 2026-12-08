"""Audit Ratmen burglary storyline and all directly linked dialogue."""
import argparse, contextlib, hashlib, io, json, re, runpy, zlib
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile
from check_human_complete import extract, normalize

ROOT = Path(__file__).resolve().parents[1]
LEVELS = ['LevelSorodonBurglary01a', 'LevelSorodonBurglary01b', 'LevelSorodonBurglary01c', 'LevelSorodonBurglary02a', 'LevelSorodonBurglary02aShop', 'LevelSorodonBurglary02b', 'LevelSorodonBurglary02c', 'LevelSorodonBurglary03a', 'LevelSorodonBurglary03b', 'LevelSorodonBurglary04a', 'LevelSorodonBurglary04b', 'LevelSorodonBurglary05a', 'LevelSorodonBurglary06', 'LevelDarkCastle01']
GROUPS = ['R12_Ballista_death', 'R12_Pikeman_death', 'R14_Blademaster_damage', 'R14_Duke_death', 'R14_Duke_turn', 'RXX_DarkCastle_intro', 'RXX_Indulf_damage', 'RXX_Indulf_impatient', 'RXX_Indulf_story', 'RXX_Lexa_damage', 'RXX_Vladamir_damage', 'RXX_Vladamir_turn']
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
        assert sum(counts.values()) == 216 and len(excluded) == 4
        for key in excluded:
            assert key == 'LevelDarkCastle01.location.name' or (key.endswith('.text') and nodes[key.split('.')[0]].get('type') == 'battle')
        for group in GROUPS:
            node = ET.fromstring(archive.read('com/aof/resource/conversation/' + group + '.xml'))
            values = extract(node, group, images, flags)
            assert values.keys() == {k for k in sources['ratmencampaign-conversations'] if k.startswith(group + '.')}
            for key, value in values.items():
                assert normalize(value) == normalize(sources['ratmencampaign-conversations'][key]), key
                assert key in zh['ratmencampaign-conversations']
            dialogues[group] = len(values)
            assert not node.findall('.//commands') and not node.findall('.//trigger-ref')
        assert sum(dialogues.values()) == 80
        assert sum(n for g, n in dialogues.items() if g not in EXISTING_GROUPS) == 40
        assert images == ['LevelSorodonBurglary01b.conversations.0', 'RXX_DarkCastle_intro.conversations.4'] and not flags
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
        p = 'LevelSorodonBurglary'
        assert cmds(p + '01a.on-select-1') == ['goto-world-map']
        assert cmds(p + '01a.on-select-2') == ['lock-level *', 'clear-units-cache A',
            'add-units-cache A * true', 'remove-units-but-heroes * false',
            'give-unit-attribute Indulf InvisibilityPotionItem true',
            'give-unit-attribute Indulf InvisibilityPotionItem true',
            'give-unit-attribute Lexa InvisibilityPotionItem true',
            'give-unit-attribute Lexa InvisibilitySpell', 'goto ' + p + '01b']
        assert cmds(p + '01b.on-win') == ['retrieve-units-cache A', 'clear-units-cache A', 'goto ' + p + '01c']
        for origin, dest in [('01c','02a'), ('02aShop','02b'), ('02c','03a'), ('03a','03b'), ('04b','06'), ('05a','06')]:
            assert cmds(p + origin + '.on-exit') == ['goto ' + p + dest]
        assert commands[p + '02a.on-exit'][-2:] == [
            dict(command='goto ' + p + '02aShop', condition="${debug}=='true'"),
            dict(command='goto ' + p + '02b', condition=None)]
        assert cmds(p + '02b.on-win') == ['remove-units Vladamir false', 'goto ' + p + '02c']
        for battle, impatient in [('01b',16),('02b',12),('03b',12)]:
            c = cmds(p + battle + '.on-init')
            assert 'give-unit-attribute Indulf ConversationOnDamage,RXX_Indulf_damage,3' in c
            assert 'give-unit-attribute Lexa ConversationOnDamage,RXX_Lexa_damage' in c
            assert f'give-unit-attribute Indulf ConversationOnTurn,RXX_Indulf_impatient,{impatient}' in c
            assert cmds(p + battle + '.on-lose') == ['goto ${defeat-level-name}']
        assert 'give-unit-attribute Vladamir ConversationOnDamage,RXX_Vladamir_damage' in cmds(p + '02b.on-init')
        assert 'give-unit-attribute Vladamir ConversationOnTurn,RXX_Vladamir_turn,3' in cmds(p + '02b.on-init')
        tasks = {k: v for k, v in triggers.items() if '.on-battle-task-' in k}
        assert len(tasks) == 4
        expected_tasks = {
            '01b.on-battle-task-1': ("(${battle-ambush}=='true')", 'give-items-direct InvisibilityPotionItem InvisibilityPotionItem InvisibilityPotionItem'),
            '01b.on-battle-task-2': ("(${battle-over}=='true')AND(${battle-ally-dead-count}=='0')", 'give-items-direct GoldBarItem'),
            '02b.on-battle-task-1': ("(${battle-over}=='true')AND(${battle-ally-dead-count}=='0')", 'give-items-direct SilverBarItem SilverBarItem SilverBarItem'),
            '02b.on-battle-task-2': ("(${battle-enemy-type-mage-count}=='0')AND(${battle-turn-number}LESS_EQUAL_7)", 'give-items-direct MagicianStaffItem'),
        }
        for suffix, (condition, command) in expected_tasks.items():
            assert tasks[p + suffix]['condition'] == condition and cmds(p + suffix) == [command]
        assert zh['ratmencampaign'][p + '02b.triggers.on-battle-task-2.text'] == '魔术师法杖：在第7回合结束前消灭法师'
        choices = {k: v for k, v in triggers.items() if '.on-select-' in k}
        assert len(choices) == 2
        assert 'give-unit-attribute Indulf EnslaveSpell' in cmds(p + '03b.on-init')
        assert 'set-val ratmencampaign-duke-captured no' in cmds(p + '03b.on-init')
        assert commands[p + '03b.on-win'] == [
            dict(command='goto ' + p + '04a', condition="${ratmencampaign-duke-captured}=='yes'"),
            dict(command='goto ' + p + '05a', condition=None)]
        assert cmds(p + '04a.on-exit') == ['give-items-direct DiamondItem RubyItem GoldBarItem GoldBarItem',
            'unlock-achievement DukeFauntleroyAchievement', 'goto ' + p + '04b']
        assert cmds(p + '06.on-exit') == ['remove-units [+New]Duke_Fauntleroy false', 'give-gold 500',
            'unlock-level LevelDarkCastle01', 'play-conversation RXX_Indulf_story', 'goto-world-map']
        bridge = triggers['LevelDarkCastle01.on-day']
        assert bridge['condition'] == '(${random}%7==0)' and bridge['executions-limit'] == '1'
        assert cmds('LevelDarkCastle01.on-day') == ['lock-level *', 'play-conversation RXX_DarkCastle_intro',
            'give-unit-attribute Indulf ImmortalityBraceletItem', 'unlock-level LevelDarkCastle01a', 'noop-final']
        assert nodes['LevelDarkCastle01'].findtext('location/position') == '0,0'
        data = zlib.decompress(archive.read('com/aof/resource/board/R14_Bedchamber.brd')[8:])
        capture_attribute = 'SetVariableOnControl,ratmencampaign-duke-captured,yes'
        assert data.count(b'\x74' + len(capture_attribute).to_bytes(2,'big') + capture_attribute.encode()) == 1
        assert boards == {
            'R12_Burglars_Ambush.brd': {'R12_Ballista_death': 1, 'R12_Pikeman_death': 1},
            'R13_Guarded_Gardens.brd': {},
            'R14_Bedchamber.brd': {'R14_Blademaster_damage': 1, 'R14_Duke_death': 1, 'R14_Duke_turn': 1}}
        scope = build['campaign_coverage']['ratmencampaign']
        content_levels = {n for n,c in counts.items() if c}
        assert content_levels <= set(scope['levels']) and set(GROUPS) <= set(scope['conversation_families'])
        assert not {'LevelSorodonBurglary02aShop','LevelDarkCastle01'} & set(scope['levels'])
        assert scope['separate_expansion_resources'] == ['quickfemaleassassindlc', 'machinewardlc']
        assert len(zh['ratmencampaign']) - 2 == 1169 and len(zh['ratmencampaign-conversations']) - 2 == 445
        assert follow == {'LevelDarkCastle01a': ['LevelDarkCastle01.on-day']}
        predecessor = 'LevelSorodonSewersRatmen03'
        assert 'unlock-level ' + p + '01a' in [c.text.strip() for c in nodes[predecessor].findall('triggers/commands')]
        report = dict(source_sha256=hashes, level_counts=counts, dialogue_counts=dialogues,
            existing_dialogue_groups_rechecked=sorted(EXISTING_GROUPS), commands=commands, triggers=triggers,
            battle_tasks=tasks, choices=choices, excluded_internal_fields=excluded, images=images, flags=flags,
            board_dialogue_name_occurrences=boards, explicit_dialogue_references=refs,
            capture_attribute=capture_attribute, capture_attribute_serialized_occurrences=1,
            follow_up_destinations=follow, dynamic_failure_exits=dynamic, predecessor_unlock=predecessor,
            new_content_entries=256, translated_main_campaign_entries=1614, source_main_campaign_entries=3710,
            separate_expansion_level_entries=616, installed=False, in_game_test=False,
            limits=['Mage task includes turn seven; source label says before turn seven.',
                    'Captured-Duke branch grants four items and achievement; both outcomes converge on fixed 500 gold.',
                    'Hidden bridge uses random modulo seven on-day condition, not a fixed seven-day delay.',
                    'Image-only invitation illustration is unchanged; properties coverage does not translate image lettering.',
                    'Static commands and serialized attributes do not establish runtime control, rewards or layout.'])
        (ROOT / 'inspection/ratmen-batch6-xml-validation.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print(json.dumps(dict(new_entries=256, nodes=14, content_nodes=12, new_dialogue_groups=8,
            dialogue_groups_checked=12, tasks=4, choices=2, inclusive_deadlines=1,
            boards=3, serialized_names=5, image_only_indices=2, status='PASS')))


if __name__ == '__main__':
    main()
