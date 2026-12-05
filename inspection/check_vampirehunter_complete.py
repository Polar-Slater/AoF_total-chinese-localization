"""Audit complete Vampire Hunter resources, endings, choices and shared dependencies."""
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
from expansion_levels import level_values, storm_internal_fields

ROOT = Path(__file__).resolve().parents[1]
STEM = 'vampirehuntercampaign'
EXPANSIONS = {'LevelZombieFranky': ('zombiefrankydlc', 114),
              'LevelNewSeaPeople': ('newseapeopledlc', 536)}
INTERNAL_LEVELS = ['LevelGraveRobbers02', 'LevelGroganRoadBandits02', 'LevelGroganTavernRogues01',
    'LevelForestTreasure02', 'LevelYazgut02', 'LevelYazgutSwampMonsters03', 'LevelYazgutOrcsFort02',
    'LevelYazgutOrcsFort04', 'LevelGrogan02', 'LevelGrogan05', 'LevelGroganFortress02',
    'LevelGroganFortress05b', 'LevelBalbus04', 'LevelBalbusHarpy02', 'LevelBalbusHarpy04',
    'LevelDarkCastleCasino03', 'LevelDarkCastleCasino06b', 'LevelDarkCastleCasinoIndulf04',
    'LevelKnightInDistress02', 'LevelBlacksmithGilrock02', 'LevelRedCrab02', 'LevelForestFriends03',
    'LevelChurchReturn03', 'LevelAngelaEndgame05', 'LevelZellanTheEndgame04',
    'LevelAngelaVampireHunterOrder03', 'LevelAngelaVampireHunterOrder05',
    'LevelZellanHellhammerCleanup02', 'LevelZellanOrcSlaveTrade02', 'LevelZellanMoonshineAlchemists02']


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game', type=Path, required=True)
    args = parser.parse_args()
    with contextlib.redirect_stdout(io.StringIO()):
        build = runpy.run_path(str(ROOT / 'build_translation.py'))
    read = build['read_properties']
    scope = json.loads((ROOT / 'translation/campaign-coverage.json').read_text(encoding='utf-8'))[STEM]
    groups = scope['conversation_families']
    assert len(groups) == 192
    assert scope['separate_expansion_resources'] == ['zombiefrankydlc', 'newseapeopledlc']
    sources, zh, hashes = {}, {}, {}
    with ZipFile(args.game / 'data/aof4-vampirehunter.zip') as archive:
        for stem in [STEM, STEM + '-conversations']:
            path = ROOT / f'source/aof4-vampirehunter/{stem}-en.properties'
            assert path.read_bytes() == archive.read('com/aof/resource/text/i18n/' + path.name)
            hashes[path.name] = hashlib.sha256(path.read_bytes()).hexdigest()
            sources[stem] = read(path, 'cp1252')
            zh[stem] = read(ROOT / f'translation/{stem}-zh.properties')
        # Two expansion namespaces are already translated in separate runtime resources.
        expansion_checks = {}
        for prefix, (expansion, expected) in EXPANSIONS.items():
            keys = {k for k in sources[STEM] if k.startswith(prefix)}
            assert len(keys) == expected and not keys & zh[STEM].keys()
            expzh = read(ROOT / f'translation/{expansion}-zh.properties')
            assert keys == expzh.keys() - {'LOCALE', 'CAMPAIGN'}
            with ZipFile(args.game / f'data/aof4-{expansion.removesuffix("dlc")}-dlc.zip') as resource:
                xml = resource.read(f'com/aof/resource/campaign/level/{STEM}/{expansion}.xml')
            selected = {k: sources[STEM][k] for k in keys | {'CAMPAIGN', 'LOCALE'}}
            derived = level_values(xml, selected, STEM)
            exclusions = storm_internal_fields() if expansion == 'newseapeopledlc' else {}
            assert derived.keys() - selected.keys() == exclusions.keys()
            assert {k: v for k, v in derived.items() if k not in exclusions} == selected
            expansion_checks[expansion] = {'entries': expected, 'current_xml_checked': True,
                                          'excluded_internal_keys': sorted(exclusions)}
        main_keys = {k for k in sources[STEM] if not k.startswith(tuple(EXPANSIONS))}
        assert main_keys == zh[STEM].keys() and len(main_keys) - 2 == 2197
        assert sources[STEM + '-conversations'].keys() == zh[STEM + '-conversations'].keys()
        root = ET.fromstring(archive.read(f'com/aof/resource/campaign/{STEM}.xml'))
        all_nodes = {n.get('name'): n for n in root.findall('levels')}
        assert len(all_nodes) == 155
        nodes = {k: v for k, v in all_nodes.items() if not k.startswith(tuple(EXPANSIONS))}
        assert len(nodes) == 153
        assert set(scope['levels']) == {k.split('.')[0] for k in main_keys if '.' in k}
        images, flags, excluded, counts = [], [], {}, {}
        commands, triggers, choices, tasks = {}, {}, {}, {}
        for field in ['title', 'description']:
            assert normalize(root.findtext(field)) == normalize(sources[STEM][field])
        for name, node in nodes.items():
            values = extract(node, name, images, flags)
            keys = {k for k in main_keys if k.startswith(name + '.')}
            excluded.update({k: v for k, v in values.items() if k not in keys})
            assert keys <= values.keys(), name
            for key in keys:
                assert normalize(values[key]) == normalize(sources[STEM][key]), key
                if key.endswith('.location.name'):
                    assert '(' + sources[STEM][key] + ')' in zh[STEM][key], key
            counts[name] = len(keys)
            for trigger in node.findall('triggers'):
                key = name + '.' + trigger.get('type')
                assert key not in triggers, key
                commands[key] = [{'command': c.text.strip(), 'condition': c.get('condition')}
                                 for c in trigger.findall('commands')]
                triggers[key] = {**trigger.attrib, 'commands': commands[key]}
                if trigger.get('type').startswith('on-select-'):
                    choices[key] = triggers[key]
                if trigger.get('type').startswith('on-battle-task-'):
                    tasks[key] = triggers[key]
        assert set(excluded) == {n + '.text' for n in INTERNAL_LEVELS}
        assert all(nodes[n].get('type') == 'battle' for n in INTERNAL_LEVELS)
        assert sum(counts.values()) + 2 == 2197
        # The enclosing campaign retains store-page stubs; current DLC resources replace their keys.
        stubs = {}
        for name in sorted(set(all_nodes) - set(nodes)):
            fields = extract(all_nodes[name], name, [], [])
            stubs[name] = {'source_absent_fields': {k: v for k, v in fields.items() if k not in sources[STEM]},
                          'different_current_fields': {k: v for k, v in fields.items()
                            if k in sources[STEM] and normalize(v) != normalize(sources[STEM][k])},
                          'choices': [dict(t.attrib, commands=[c.text.strip() for c in t.findall('commands')])
                                      for t in all_nodes[name].findall('triggers')]}
            ts = all_nodes[name].findall('triggers')
            assert len(ts) == 2
            assert [c.text.strip() for c in ts[0].findall('commands')][0].startswith('open-page https://store.steampowered.com/app/')
            assert [c.text.strip() for c in ts[1].findall('commands')] == ['goto-world-map']
        assert sum(len(v['source_absent_fields']) for v in stubs.values()) == 18
        dialogue_counts, trigger_refs = {}, {}
        for group in groups:
            node = ET.fromstring(archive.read('com/aof/resource/conversation/' + group + '.xml'))
            assert not node.findall('.//commands'), group
            refs = [dict(v.attrib) for v in node.findall('.//trigger-ref')]
            if refs:
                trigger_refs[group] = refs
            values = extract(node, group, images, flags)
            assert values.keys() == {k for k in sources[STEM + '-conversations'] if k.startswith(group + '.')}, group
            for key, value in values.items():
                assert normalize(value) == normalize(sources[STEM + '-conversations'][key]), key
            dialogue_counts[group] = len(values)
        assert sum(dialogue_counts.values()) == 1775
        boards = {}
        for node in nodes.values():
            board = node.findtext('board-file')
            if not board or board in boards:
                continue
            raw = archive.read('com/aof/resource/board/' + board)
            assert raw.startswith(b'BAT-ZIP-')
            data = zlib.decompress(raw[8:])
            assert data.startswith(bytes.fromhex('aced0005'))
            boards[board] = {g: data.count(b'\x74' + len(g).to_bytes(2, 'big') + g.encode('ascii'))
                             for g in groups if b'\x74' + len(g).to_bytes(2, 'big') + g.encode('ascii') in data}
        runtime_keys = {k for v in build['runtime_values'].values() for k in v}
        available = {k.split('.conversations.')[0] for k in runtime_keys if '.conversations.' in k}
        explicit, follow_ups, dynamic_exits = {}, {}, {}
        for key, values in commands.items():
            for value in values:
                command = value['command']
                for group in re.findall(r'(?:ConversationOn[A-Za-z]+,|play-conversation\s+)([A-Za-z0-9_]+)', command):
                    assert group in available, (key, group)
                    explicit.setdefault(group, []).append(key)
                for dest in re.findall(r'(?:goto|unlock-level)\s+(Level[A-Za-z0-9_]+)', command):
                    if dest not in all_nodes:
                        follow_ups.setdefault(dest, []).append(key)
                if command.startswith('goto ${'):
                    dynamic_exits.setdefault(key, []).append(command)
        deadlines = 0
        for key, task in tasks.items():
            label = zh[STEM][key.replace('.on-battle-task-', '.triggers.on-battle-task-') + '.text']
            match = re.search(r'\$\{battle-turn-number\}LESS_EQUAL_(\d+)', task.get('condition', ''))
            if match:
                assert f'第{match[1]}回合结束前' in label, (key, label)
                deadlines += 1

        def cmds(key):
            return [v['command'] for v in commands[key]]

        assert cmds('LevelForestFriends01.on-exit')[2:4] == ['add-units-cache C Nazell false', 'remove-units Nazell false']
        assert 'give-elite dryadsorceress Nairi' in cmds('LevelForestFriends01.on-exit')
        assert 'give-elite driderwarrior Balvar' in cmds('LevelForestFriends01.on-exit')
        assert cmds('LevelForestFriends05.on-exit') == ['remove-units Balvar false', 'remove-units Nairi false',
            'retrieve-units-cache C', 'clear-units-cache C', 'unlock-level LevelChurchReturn01',
            'play-conversation VXX_Nazell_return', 'goto-world-map']
        assert cmds('LevelChurchReturn03.on-win')[-1] == 'goto LevelChurchReturn04'
        assert cmds('LevelChurchReturn03.on-lose') == ['goto LevelDefeatChurchReturn']
        assert cmds('LevelChurchReturn05.on-select-2') == ['lock-level *', 'goto LevelChurchReturn06']
        for i, target in [(1, 'LevelAngelaTheBadEnd01'), (2, 'LevelAngelaEndgame03'), (3, 'LevelZellanTheEndgame01')]:
            assert cmds(f'LevelAngelaEndgame02b.on-select-{i}')[-1] == 'goto ' + target
        for i, threshold in [(2, 3), (3, 5)]:
            cond = choices[f'LevelAngelaEndgame02b.on-select-{i}']['condition']
            assert cond.endswith('GREATER_EQUAL_' + str(threshold)) and cond.count('parseInt') == 5
        assert 'change-unit-name Nazell Zellan' in cmds('LevelAngelaEndgame02b.on-select-3')
        assert 'give-unit blackirongolem Juggernaut_Golem true' in cmds('LevelAngelaEndgame02b.on-select-3')
        assert 'give-unit-attribute Juggernaut_Golem Regular' in cmds('LevelAngelaEndgame02b.on-select-3')
        assert cmds('LevelAngelaEndgame02b.on-select-3')[-5:-3] == ['give-gold 16000', 'reset-random-levels']
        assert len(commands['LevelAngelaEndgame03.on-init']) == 6
        assert cmds('LevelAngelaEndgame03.on-init')[-1] == 'play-conversation VXX_Clue_summary'
        for clue, command in zip(['GolemPiece', 'MechanicHeart', 'CrulIsland', 'DilboTalk', 'DemonicTongue'],
                                 commands['LevelAngelaEndgame03.on-init'][:5]):
            assert command == {'command': f'play-conversation VXX_Clue_{clue}_info',
                               'condition': "${vampirehunter-campaign-clue-" + clue + "-counter}!='0'"}
        for name, target in [('LevelAngelaEndgame04', 'LevelAngelaEndgame04b'),
                             ('LevelZellanTheEndgame02', 'LevelZellanTheEndgame02b')]:
            assert cmds(name + '.on-select-1') == ['goto-world-map']
            assert cmds(name + '.on-select-2') == ['lock-level *', 'goto ' + target]
        for name, won, lost in [('LevelAngelaEndgame05', 'LevelAngelaEndgame06', 'LevelAngelaDefeat'),
                                ('LevelZellanTheEndgame04', 'LevelZellanTheEnd01', 'LevelZellanDefeat')]:
            assert cmds(name + '.on-win') == ['give-unit-experience * 200', 'goto ' + won]
            assert cmds(name + '.on-lose') == ['goto ' + lost]
            assert cmds(name + '.on-battle-task-1') == ['give-items-direct DiamondItem DiamondItem DiamondItem']
        for name in ['LevelAngelaTheBadEnd02', 'LevelAngelaTheGoodEnd01']:
            assert cmds(name + '.on-exit') == ['ask-for-review', 'win-game false',
                'unlock-level LevelAngelaVampireHunterOrder01', 'goto-world-map']
        assert cmds('LevelZellanTheEnd02.on-exit') == ['ask-for-review', 'win-game false',
            'unlock-level LevelZellanWorkshopBase01', 'unlock-level LevelZellanHellhammerCleanup01',
            'unlock-level LevelZellanOrcSlaveTrade01', 'unlock-level LevelZellanMoonshineAlchemists01', 'goto-world-map']
        assert cmds('LevelAngelaVampireHunterOrder04.on-exit') == ['unlock-achievement VampireHunterOrderAchievement',
            'clear-units-cache A', 'add-units-cache A * true', 'remove-units-but-heroes * false',
            'goto LevelAngelaVampireHunterOrder05']
        assert cmds('LevelAngelaVampireHunterOrder05.on-win') == ['give-unit-experience * 200',
            'retrieve-units-cache A', 'clear-units-cache A', 'goto LevelAngelaVampireHunterOrder06']
        assert cmds('LevelAngelaVampireHunterOrder06.on-exit') == ['play-conversation VXX_VampireHunterOrder_info', 'goto-world-map']
        cleanup = ['HellhammerCleanup', 'OrcSlaveTrade', 'MoonshineAlchemists']
        for branch in cleanup:
            row = commands[f'LevelZellan{branch}03.on-exit']
            assert row[0]['command'] == f'set-val vampirehunter-campaign-quest-{branch}-counter 1'
            assert row[1]['command'] == 'unlock-achievement CrimeEmpireAchievement'
            assert row[2]['command'] == 'play-conversation VXX_ZellanCrimeEmpire_info'
            assert row[1]['condition'] == row[2]['condition']
            assert all("${vampirehunter-campaign-quest-" + b + "-counter}=='1'" in row[1]['condition']
                       for b in cleanup if b != branch)
        expected_tasks = {'LevelRedCrab02': 'give-item CrabPincersItem',
            'LevelForestFriends03': 'give-item DarkElvesStaffItem',
            'LevelAngelaVampireHunterOrder03': 'give-gold 1000',
            'LevelZellanHellhammerCleanup02': 'give-item GoldBarItem',
            'LevelZellanOrcSlaveTrade02': 'give-gold 1000',
            'LevelZellanMoonshineAlchemists02': 'give-items-direct ImprovedMagicPotionItem ImprovedMagicPotionItem'}
        for name, command in expected_tasks.items():
            assert cmds(name + '.on-battle-task-1') == [command]

        # Shared-base labels remain in shared totals; validate fields and their VXX calls.
        base = ET.fromstring(archive.read('com/aof/resource/campaign/level/shared/seapeople-base.xml'))
        shared_source = read(ROOT / 'source/aof-data/shared-en.properties', 'cp1252')
        base_choices, base_commands, base_counts = {}, {}, {}
        for node in base.iter('levels'):
            name = node.get('name')
            fields = extract(node, name, [], [])
            base_counts[name] = 0
            for key, value in fields.items():
                if key in shared_source:
                    assert normalize(value) == normalize(shared_source[key]), key
                    assert key in runtime_keys, key
                    base_counts[name] += 1
            for trigger in node.findall('triggers'):
                key = name + '.' + trigger.get('type')
                cmd = [{'command': c.text.strip(), 'condition': c.get('condition')} for c in trigger.findall('commands')]
                base_commands[key] = cmd
                if trigger.get('type').startswith('on-select-'):
                    base_choices[key] = dict(trigger.attrib, commands=cmd)
                for c in cmd:
                    for group in re.findall(r'play-conversation\s+([A-Za-z0-9_]+)', c['command']):
                        assert group in available, (key, group)
        for refs in trigger_refs.values():
            for ref in refs:
                target = ref['level'] + '.' + ref['type']
                assert target in choices or target in base_choices, target
                assert ref['level'] + '.triggers.' + ref['type'] + '.text' in runtime_keys
        linked = set(explicit) | {g for b in boards.values() for g in b}
        external = {g: [] for g in groups if g not in linked}
        search_paths = [args.game / 'data/aof4-vampirehunter.zip', args.game / 'aof-data.zip', args.game / 'aof.jar']
        for path in search_paths:
            with ZipFile(path) as resource:
                for filename in resource.namelist():
                    if not filename.endswith(('.xml', '.class')) or '/conversation/' in filename or '/test/' in filename:
                        continue
                    raw = resource.read(filename)
                    if filename.endswith('.xml'):
                        raw = ET.tostring(ET.fromstring(raw), encoding='utf-8')
                    for group in external:
                        if group.encode('ascii') in raw:
                            external[group].append(path.name + ':' + filename)
        all_boards = {}
        for filename in archive.namelist():
            if not filename.endswith('.brd'):
                continue
            raw = archive.read(filename)
            assert raw.startswith(b'BAT-ZIP-')
            data = zlib.decompress(raw[8:])
            found = {g: data.count(b'\x74' + len(g).to_bytes(2, 'big') + g.encode('ascii'))
                     for g in external if b'\x74' + len(g).to_bytes(2, 'big') + g.encode('ascii') in data}
            all_boards[filename] = found
            for g in found:
                external[g].append('aof4-vampirehunter.zip:' + filename)
        unverified = sorted(g for g, locations in external.items() if not locations)
        assert unverified == ['V03_RoyalGuard_damage', 'V07_MandrakeRoot_damage',
                              'V11_Angela_turn', 'VXX_Please_review_us']
        assert len(choices) == 62 and len(tasks) == 36 and deadlines == 33
        assert len(boards) == 34 and sum(sum(v.values()) for v in boards.values()) == 206
        assert len(images) == 25 and len(flags) == 53
        assert len(base_choices) == 24 and sum(base_counts.values()) == 55
        assert set(follow_ups) == {'LevelSeaPeoplePlayerBase01'}
        assert set(nodes) - set(scope['levels']) == {'LevelBrassShieldInn02', 'LevelBalbus03b',
            'LevelDarkCastleCasino06b', 'LevelZellanTheEndgame03', 'LevelAngelaVampireHunterOrder05'}
        report = {'source_sha256': hashes, 'content_entries': 3972, 'source_content_entries': 3972,
            'level_counts': counts, 'title_and_description_entries': 2, 'dialogue_counts': dialogue_counts,
            'commands': commands, 'triggers': triggers, 'choices': choices, 'battle_tasks': tasks,
            'inclusive_deadlines_checked': deadlines, 'excluded_internal_fields': excluded,
            'source_only_keys_in_main_scope': [], 'images': images, 'flags': flags,
            'dialogue_trigger_references': trigger_refs, 'board_dialogue_name_occurrences': boards,
            'explicit_dialogue_references': explicit, 'shared_follow_up_destinations': follow_ups,
            'dynamic_exits': dynamic_exits, 'external_references': external,
            'unverified_reference_groups': unverified, 'shared_base_choices': base_choices,
            'shared_base_field_counts': base_counts, 'shared_base_commands': base_commands,
            'all_archive_boards_additional_name_references': all_boards,
            'separate_current_expansion_checks': expansion_checks, 'enclosing_campaign_expansion_stubs': stubs,
            'limits': ['Counts measure source entries, not words or whole-game completion.',
                       'Script and serialized-name checks do not verify runtime behavior or layout.',
                       'Old expansion store stubs are documented separately; current expansion XML is used.',
                       'Script-generated English remains outside this coverage.'],
            'installed': False, 'in_game_test': False}
        (ROOT / 'inspection/vampirehunter-complete-xml-validation.json').write_text(
            json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print(json.dumps({'entries': 3972, 'main_xml_nodes': len(nodes), 'content_groups': sum(v > 0 for v in counts.values()),
            'dialogue_groups': len(groups), 'choices': len(choices), 'tasks': len(tasks), 'deadlines': deadlines,
            'boards': len(boards), 'board_name_occurrences': sum(sum(v.values()) for v in boards.values()),
            'images': len(images), 'flags': len(flags), 'trigger_refs': trigger_refs, 'unverified': unverified,
            'follow_ups': follow_ups, 'base_choices': len(base_choices), 'base_fields': sum(base_counts.values()),
            'stubs': len(stubs), 'all_archive_boards': len(all_boards)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
