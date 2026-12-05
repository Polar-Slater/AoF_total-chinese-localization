"""Audit Dark Castle Casino, Indulf branches, battle outcomes and shared game entrances."""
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
LEVELS = ['LevelDarkCastleCasino01', 'LevelDarkCastleCasino01a', 'LevelDarkCastleCasino02', 'LevelDarkCastleCasino03', 'LevelDarkCastleCasino02b', 'LevelDarkCastleCasino04', 'LevelDarkCastleCasino05', 'LevelDarkCastleCasino06', 'LevelDarkCastleCasino06b', 'LevelDarkCastleCasinoIndulf01', 'LevelDarkCastleCasinoIndulf02', 'LevelDarkCastleCasinoIndulf03', 'LevelDarkCastleCasinoIndulf04', 'LevelDarkCastleCasinoIndulf05', 'LevelDefeatIndulf']
GROUPS = ['V18_Angela_damage', 'V18_Berserker_damage', 'V18_DwarvenEngineer_damage', 'V18_DwarvenRogue_damage', 'V19_Angela_damage', 'V19_Mage_damage', 'V19_Nazell_damage', 'V19_Ogre_damage', 'V20_Indulf_damage', 'V20_IronGolem_death', 'VXX_Angela_damage2', 'VXX_Angela_impatient', 'VXX_Clue_gain', 'VXX_DarkCastleCasino_Dilbo_info', 'VXX_DarkCastleCasino_Drunks_lose', 'VXX_DarkCastleCasino_Drunks_won', 'VXX_DarkCastleCasino_FifthCrimeLord_info', 'VXX_DarkCastleCasino_Indulf_exit', 'VXX_DarkCastleCasino_Indulf_game', 'VXX_DarkCastleCasino_Indulf_info', 'VXX_DarkCastleCasino_Indulf_info_2', 'VXX_DarkCastleCasino_Indulf_select', 'VXX_DarkCastleCasino_Indulf_story', 'VXX_DarkCastleCasino_IronKiller_info', 'VXX_DarkCastleCasino_Mordin_info', 'VXX_DarkCastleCasino_enter', 'VXX_Franky_damage', 'VXX_Nazell_damage2', 'VXX_Nazell_damage3']
PRELUDE = ['VXX_Tavern_Indulf_info']
SHARED = ['SXX_GameCards_init_select', 'SXX_GameCups_init_select', 'SXX_GameDice_init_select']
INTERNAL = {'LevelDarkCastleCasino03.text': 'battle with rowdy drunks on casino floor - only heroes', 'LevelDarkCastleCasino06b.text': 'battle with casino guards outside tavern at night', 'LevelDarkCastleCasinoIndulf04.text': 'STORY BATTLE - 3x Iron Golem attack on casino guards in casino'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game', type=Path, required=True)
    args = parser.parse_args()
    with contextlib.redirect_stdout(io.StringIO()):
        build = runpy.run_path(str(ROOT / 'build_translation.py'))
    read = build['read_properties']
    sources, zh, hashes = {}, {}, {}
    with ZipFile(args.game / 'data/aof4-vampirehunter.zip') as archive:
        for stem in ['vampirehuntercampaign', 'vampirehuntercampaign-conversations']:
            p = ROOT / f'source/aof4-vampirehunter/{stem}-en.properties'
            assert p.read_bytes() == archive.read('com/aof/resource/text/i18n/' + p.name)
            hashes[p.name] = hashlib.sha256(p.read_bytes()).hexdigest()
            sources[stem] = read(p, 'cp1252')
            zh[stem] = read(ROOT / f'translation/{stem}-zh.properties')
        root = ET.fromstring(archive.read('com/aof/resource/campaign/vampirehuntercampaign.xml'))
        nodes = {n.get('name'): n for n in root.findall('levels')}
        counts, dialogue_counts, commands, triggers, boards, trigger_refs = {}, {}, {}, {}, {}, {}
        images, flags, empty = [], [], []

        def check_fields(node, prefix, stem):
            fields = extract(node, prefix, images, flags)
            if prefix + '.text' in INTERNAL:
                assert node.get('type') == 'battle'
                assert fields.pop(prefix + '.text') == INTERNAL[prefix + '.text']
            assert fields.keys() == {k for k in sources[stem] if k.startswith(prefix + '.')}, prefix
            for key, value in fields.items():
                assert normalize(value) == normalize(sources[stem][key]), key
                assert key in zh[stem], key
                if key.endswith('.location.name'):
                    assert '(' + sources[stem][key] + ')' in zh[stem][key], key
            return len(fields)

        for name in LEVELS:
            node = nodes[name]
            counts[name] = check_fields(node, name, 'vampirehuntercampaign')
            if counts[name] == 0:
                assert name == 'LevelDarkCastleCasino06b' and node.get('type') == 'battle'
                empty.append(name)
            for trigger in node.findall('triggers'):
                key = name + '.' + trigger.get('type')
                commands[key] = [{'command': c.text.strip(), 'condition': c.get('condition')}
                                 for c in trigger.findall('commands')]
                triggers[key] = {**trigger.attrib, 'commands': commands[key]}
            filename = node.findtext('board-file')
            if filename:
                raw = archive.read('com/aof/resource/board/' + filename)
                assert raw.startswith(b'BAT-ZIP-')
                data = zlib.decompress(raw[8:])
                assert data.startswith(bytes.fromhex('aced0005'))
                all_groups = {k.split('.')[0] for k in sources['vampirehuntercampaign-conversations'] if '.' in k}
                found = {g: data.count(b'\x74' + len(g).to_bytes(2, 'big') + g.encode('ascii')) for g in all_groups}
                boards[filename] = {g: n for g, n in found.items() if n}
        for group in GROUPS + PRELUDE:
            node = ET.fromstring(archive.read('com/aof/resource/conversation/' + group + '.xml'))
            assert not node.findall('.//commands')
            dialogue_counts[group] = check_fields(node, group, 'vampirehuntercampaign-conversations')
            for i, ref in enumerate(node.findall('.//trigger-ref')):
                target = ref.get('level') + '.' + ref.get('type')
                assert target in triggers and 'text' in triggers[target], target
                key = ref.get('level') + '.triggers.' + ref.get('type') + '.text'
                assert key in zh['vampirehuntercampaign'], key
                trigger_refs[group + '.' + str(i)] = dict(ref.attrib)
        assert sum(counts.values()) == 204
        assert sum(dialogue_counts[g] for g in GROUPS) == 379  # 351 new, 28 existing.
        assert dialogue_counts[PRELUDE[0]] == 16
        assert empty == ['LevelDarkCastleCasino06b'] and len(trigger_refs) == 3
        assert len(images) == 6 and len(flags) == 4
        assert boards == {'V18_Casino_Drunkards.brd': {'V18_Berserker_damage': 1, 'V18_DwarvenRogue_damage': 2, 'V18_DwarvenEngineer_damage': 2}, 'V19_Casino_Guards.brd': {'V19_Ogre_damage': 2, 'V19_Mage_damage': 1}, 'V20_Indulf_Rescue.brd': {'V20_IronGolem_death': 3, 'V20_Indulf_damage': 1}}
        available = {k.split('.conversations.')[0] for v in build['runtime_values'].values() for k in v if '.conversations.' in k}
        refs, follow_ups, dynamic_exits = {}, {}, {}
        for key, cmd in commands.items():
            for c in cmd:
                for group in re.findall(r'(?:ConversationOn[A-Za-z]+,|play-conversation\s+)([A-Za-z0-9_]+)', c['command']):
                    assert group in available, (key, group)
                    refs.setdefault(group, []).append(key)
                for dest in re.findall(r'(?:goto|unlock-level)\s+(Level[A-Za-z0-9_]+)', c['command']):
                    assert dest in nodes, dest
                    if dest not in LEVELS:
                        follow_ups.setdefault(dest, []).append(key)
                if c['command'].startswith('goto ${'):
                    dynamic_exits.setdefault(key, []).append(c['command'])
        assert set(GROUPS) | set(SHARED) == set(refs) | {g for b in boards.values() for g in b}
        choices = {k: v for k, v in triggers.items() if '.on-select-' in k}
        tasks = {k: v for k, v in triggers.items() if '.on-battle-task-' in k}
        assert len(choices) == 21 and len(tasks) == 1

        def cmds(key):
            return [c['command'] for c in commands[key]]

        assert cmds('LevelDarkCastleCasino01.on-select-1') == ['goto-world-map']
        assert cmds('LevelDarkCastleCasino01.on-select-2') == ['lock-level *', 'goto LevelDarkCastleCasino01a']
        assert cmds('LevelDarkCastleCasino01a.on-exit') == ['unlock-level LevelDarkCastleCasino02',
            'play-conversation VXX_DarkCastleCasino_enter', 'goto LevelDarkCastleCasino02']
        assert triggers['LevelDarkCastleCasino02.on-init']['executions-limit'] == '1'
        assert triggers['LevelDarkCastleCasino02.on-init']['condition'] == "(${vampirehunter-campaign-quest-indulf-state}=='1')AND(${vampirehunter-campaign-quest-yazgut-state}=='9')AND(${vampirehunter-campaign-quest-grogan-state}=='9')AND(${vampirehunter-campaign-quest-balbus-state}=='9')"
        assert cmds('LevelDarkCastleCasino02.on-init') == ['set-val vampirehunter-campaign-quest-indulf-state 2',
            'play-conversation VXX_DarkCastleCasino_Indulf_select true']
        for index, game in [(2, 'Dice'), (3, 'Cups')]:
            key = f'LevelDarkCastleCasino02.on-select-{index}'
            assert commands[key][0] == {'command': 'goto LevelDarkCastleCasino03',
                'condition': "(${random-per-hour}%4=='1')AND(${casino-brawl-available}!='no')"}
            assert cmds(key)[1:] == ['set-val return-level-name ${level-name}', f'play-conversation SXX_Game{game}_init_select true']
        assert choices['LevelDarkCastleCasino02.on-select-4']['condition'] == "${vampirehunter-campaign-quest-indulf-state}=='1'"
        assert commands['LevelDarkCastleCasino02.on-select-4'] == [
            {'command': 'play-conversation VXX_DarkCastleCasino_Indulf_info', 'condition': "${casino-indulf-asked}!='yes'"},
            {'command': 'play-conversation VXX_DarkCastleCasino_Indulf_info_2 true', 'condition': "${casino-indulf-asked}=='yes'"},
            {'command': 'set-val casino-indulf-asked yes', 'condition': None}, {'command': 'goto *', 'condition': None}]
        restore = ['set-val casino-brawl-available no', 'clear-units-cache EXTRA',
            'remove-units-but-heroes [-New]* false', 'retrieve-units-cache A', 'clear-units-cache A']
        assert cmds('LevelDarkCastleCasino03.on-init')[0] == 'add-units-cache A * true'
        assert cmds('LevelDarkCastleCasino03.on-win') == restore + ['play-conversation VXX_DarkCastleCasino_Drunks_won',
            'give-item RandomItem,2', 'give-unit-experience * 60', 'goto LevelDarkCastleCasino02']
        assert cmds('LevelDarkCastleCasino03.on-lose') == restore + ['play-conversation VXX_DarkCastleCasino_Drunks_lose',
            'give-unit-experience * 60', 'goto LevelDarkCastleCasino02']
        for index in [1, 2, 3]:
            assert cmds(f'LevelDarkCastleCasino02b.on-select-{index}') == ['goto LevelDarkCastleCasino04']
        clue = ['play-conversation VXX_DarkCastleCasino_Dilbo_info true',
            'set-val vampirehunter-campaign-clue-DilboTalk-counter 1', 'play-conversation VXX_Clue_gain true', 'goto *']
        for key in ['LevelDarkCastleCasino04.on-select-1', 'LevelDarkCastleCasinoIndulf01.on-select-6']:
            assert cmds(key) == clue
            assert choices[key]['condition'] == "${vampirehunter-campaign-clue-DilboTalk-counter}!='1'"
        assert choices['LevelDarkCastleCasino04.on-select-2']['condition'] == '${gold}GREATER_EQUAL_200'
        assert cmds('LevelDarkCastleCasino04.on-select-2') == ['give-gold -200', 'goto LevelDarkCastleCasino05']
        assert cmds('LevelDarkCastleCasino04.on-select-3') == ['goto LevelDarkCastleCasino06']
        to_indulf = ['lock-level LevelDarkCastleCasino02', 'unlock-level LevelDarkCastleCasinoIndulf01', 'goto LevelDarkCastleCasinoIndulf01']
        assert cmds('LevelDarkCastleCasino05.on-exit') == to_indulf
        assert cmds('LevelDarkCastleCasino06.on-exit') == ['goto LevelDarkCastleCasino06b']
        assert cmds('LevelDarkCastleCasino06b.on-win') == ['give-unit-experience * 60'] + to_indulf
        assert cmds('LevelDarkCastleCasino06b.on-lose') == ['goto LevelDefeatIndulf']
        assert cmds('LevelDarkCastleCasinoIndulf01.on-init') == ['play-conversation VXX_DarkCastleCasino_Mordin_info']
        assert cmds('LevelDarkCastleCasinoIndulf01.on-select-1') == ['goto-world-map']
        for index, game in [(2, 'Cards'), (3, 'Dice'), (4, 'Cups')]:
            assert cmds(f'LevelDarkCastleCasinoIndulf01.on-select-{index}') == ['set-val vampirehunter-campaign-quest-indulf-state 3',
                'play-conversation VXX_DarkCastleCasino_Indulf_game', 'set-val return-level-name ${level-name}',
                f'play-conversation SXX_Game{game}_init_select true']
        for index, group in [(5, 'FifthCrimeLord_info'), (7, 'Indulf_story'), (8, 'IronKiller_info')]:
            key = f'LevelDarkCastleCasinoIndulf01.on-select-{index}'
            assert choices[key]['executions-limit'] == '1'
            assert cmds(key) == ['play-conversation VXX_DarkCastleCasino_' + group + (' true' if index == 7 else ''), 'goto *']
        assert choices['LevelDarkCastleCasinoIndulf01.on-select-9']['condition'] == "${vampirehunter-campaign-quest-indulf-state}=='3'"
        assert cmds('LevelDarkCastleCasinoIndulf01.on-select-9') == ['goto LevelDarkCastleCasinoIndulf02']
        assert cmds('LevelDarkCastleCasinoIndulf02.on-exit') == ['goto LevelDarkCastleCasinoIndulf03']
        assert cmds('LevelDarkCastleCasinoIndulf03.on-exit') == ['clear-units-cache A', 'add-units-cache A * true',
            'remove-units-but-heroes * false', 'goto LevelDarkCastleCasinoIndulf04']
        assert cmds('LevelDarkCastleCasinoIndulf04.on-win') == ['give-unit-experience * 100', 'retrieve-units-cache A',
            'clear-units-cache A', 'goto LevelDarkCastleCasinoIndulf05']
        assert cmds('LevelDarkCastleCasinoIndulf04.on-lose') == ['goto LevelDefeatIndulf']
        task = 'LevelDarkCastleCasinoIndulf04.on-battle-task-1'
        assert tasks[task]['condition'] == "(${battle-team-Iron_Killer-unit-count}=='0')AND(${battle-turn-number}LESS_EQUAL_6)"
        assert cmds(task) == ['give-item MagicalHourglassItem']
        assert '第6回合结束前' in zh['vampirehuntercampaign'][task.replace('.on-', '.triggers.on-') + '.text']
        assert cmds('LevelDarkCastleCasinoIndulf05.on-exit') == ['set-val vampirehunter-campaign-quest-indulf-state 9',
            'lock-level LevelDarkCastleCasinoIndulf01', 'play-conversation VXX_DarkCastleCasino_Indulf_exit',
            'unlock-level LevelRedCrab01', 'goto-world-map']
        assert set(follow_ups) == {'LevelRedCrab01'}
        assert cmds('LevelDefeatIndulf.on-exit') == ['unlock-achievement BattleLostAchievement', 'end-game']
        assert nodes['LevelDefeatIndulf'].findtext('save-game-disabled') == 'true'
        entrance = nodes['LevelBrassShieldInn01b'].find("triggers[@type='on-select-15']")
        assert [c.text.strip() for c in entrance.findall('commands')] == ['play-conversation VXX_Tavern_Indulf_info true',
            'unlock-level LevelDarkCastleCasino01', 'goto *']
        assert entrance.get('condition') == "(${vampirehunter-campaign-quest-indulf-state}=='1')AND(${hero-Angela-type}!='')"

        shared_dependencies = {}
        with ZipFile(args.game / 'aof-data.zip') as shared_archive:
            shared_sources = {}
            for stem in ['shared', 'shared-conversations']:
                p = ROOT / f'source/aof-data/{stem}-en.properties'
                assert p.read_bytes() == shared_archive.read('com/aof/resource/text/i18n/' + p.name)
                shared_sources[stem] = read(p, 'cp1252')
            for group in SHARED:
                dialogue = ET.fromstring(shared_archive.read('com/aof/resource/conversation/' + group + '.xml'))
                fields = extract(dialogue, group, [], [])
                assert fields.keys() == {k for k in shared_sources['shared-conversations'] if k.startswith(group + '.')}
                for key, value in fields.items():
                    assert normalize(value) == normalize(shared_sources['shared-conversations'][key])
                    assert key in build['runtime_values']['shared-conversations-zh.properties']
                game = group.split('_')[1][4:].lower()
                shared_root = ET.fromstring(shared_archive.read(f'com/aof/resource/campaign/level/shared/shared-game-{game}.xml'))
                shared_nodes = {n.get('name'): n for n in shared_root.iter('levels')}
                targets = []
                for ref in dialogue.findall('.//trigger-ref'):
                    target = shared_nodes[ref.get('level')].find("triggers[@type='" + ref.get('type') + "']")
                    key = ref.get('level') + '.triggers.' + ref.get('type') + '.text'
                    assert target is not None and target.get('text')
                    assert normalize(target.get('text')) == normalize(shared_sources['shared'][key])
                    assert key in build['runtime_values']['shared-zh.properties']
                    targets.append(dict(ref.attrib))
                shared_dependencies[group] = {'content_entries': len(fields), 'trigger_references': targets}
        report = {'source_sha256': hashes, 'new_content_entries': 555,
                  'new_level_entries': 204, 'new_dialogue_entries': 351,
                  'existing_entries_in_checked_groups': 28, 'existing_prelude_entries_checked': 16,
                  'shared_game_dependencies': shared_dependencies,
                  'level_counts': counts, 'dialogue_counts': dialogue_counts,
                  'text_free_levels': empty, 'triggers': triggers, 'choices': choices,
                  'battle_tasks': tasks, 'dialogue_trigger_references': trigger_refs,
                  'board_dialogue_name_occurrences': boards, 'explicit_dialogue_references': refs,
                  'follow_up_destinations_outside_batch': follow_ups, 'dynamic_exits': dynamic_exits,
                  'images': images, 'flags': flags,
                  'excluded_internal_fields': list(INTERNAL),
                  'source_only_keys_in_scope': [],
                  'limits': ['Red Crab is an unlocked follow-up outside this batch.',
                             'Shared game entry text and trigger targets are checked; script-generated English and game outcomes remain outside campaign totals.',
                             'Casino brawl cache restoration and RandomItem,2 are recorded without inferring runtime item selection.',
                             'Suite access tests state 3, set before the shared game starts; fixed winnings prose does not establish a required victory or room charge.',
                             'The task checks the entire Iron_Killer team count, while the original label says all golems.',
                             'The exit dialogue says three crime lords died despite earlier Balbus escape dialogue (TXT-021); original meaning is preserved.',
                             'Static checks do not establish cache behavior, gambling control flow, recruitment or layout.'],
                  'installed': False, 'in_game_test': False}
    (ROOT / 'inspection/vampirehunter-batch8-xml-validation.json').write_bytes((json.dumps(report, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
    print(json.dumps({'new_entries': 555, 'xml_nodes': len(LEVELS), 'checked_groups': len(GROUPS) + len(PRELUDE),
                      'choices': len(choices), 'trigger_refs': len(trigger_refs), 'images': len(images),
                      'flags': len(flags), 'follow_ups': follow_ups}, ensure_ascii=False))


if __name__ == '__main__':
    main()
