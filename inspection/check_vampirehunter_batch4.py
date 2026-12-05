"""Audit Grogan, mine and fortress branches, road encounters and Gilrock workshop."""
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
LEVELS = ['LevelGroganRoadBandits01', 'LevelGroganRoadBandits02', 'LevelGroganRoadBandits03', 'LevelGroganTavernRogues01', 'LevelGroganTavernRogues02', 'LevelGrogan01', 'LevelGrogan02', 'LevelGrogan03', 'LevelGrogan04', 'LevelGrogan05', 'LevelGrogan06', 'LevelGroganFortress01', 'LevelGroganFortress02', 'LevelGroganFortress03', 'LevelGroganFortress04', 'LevelGroganFortress05', 'LevelGroganFortress05b', 'LevelGroganFortress06', 'LevelGroganFortress08', 'LevelBlacksmithGilrock01', 'LevelBlacksmithGilrock02', 'LevelBlacksmithGilrock03', 'LevelBlacksmithGilrock04', 'LevelDefeatGrogan']
GROUPS = ['V06_DwarvenRogue_damage', 'V06_DwarvenRogue_death', 'V06_DwarvenRogue_turn', 'V06_DwarvenWarrior_damage', 'V11_DwarfMine_activation', 'V11_DwarfWarrior_damage', 'V11_DwarfWarrior_death', 'V11_Gunner_death', 'V11_TeslaGunner_death', 'V12_Angela_damage', 'V12_ElderFungusoid_death', 'V12_Fungusoid_damage', 'V12_Fungusoid_death', 'V12_Slime_death', 'V13_Grogan_death', 'V13_IronGolem_death', 'V13_IronGolem_turn', 'V13_Nazell_damage', 'V14_Angela_damage', 'V14_InsectoidBrute_death', 'V14_InsectoidHunter_damage', 'V14_Insectoid_death', 'V22_Angela_damage', 'V22_Gilrock_damage', 'V22_Gilrock_turn', 'V22_Nazell_damage', 'VXX_Angela_damage', 'VXX_Angela_damage2', 'VXX_Angela_impatient', 'VXX_Clue_gain', 'VXX_Franky_damage', 'VXX_Gilrock_Gunther_welcome', 'VXX_GroganFortress_earthquake', 'VXX_GroganFortress_wounds', 'VXX_IronGolem_damage', 'VXX_Nazell_damage', 'VXX_Nazell_damage2', 'VXX_NextClue_info']
INTERNAL = {'LevelGroganRoadBandits02.text': 'OPTIONAL (BATTLE) - Bandits on the road', 'LevelGroganTavernRogues01.text': 'OPTIONAL (BATTLE) - Dwarven Rogues outside the Brass Shield Inn', 'LevelGrogan02.text': 'STORY BATTLE - Dwarf Tesla Gunners at entrance of the Claw Mountains iron mine', 'LevelGrogan05.text': 'battle with Fungusoids in mountain tunnels', 'LevelGroganFortress02.text': 'STORY BATTLE - Faceoff with damaged Iron Golems + Dwarf guards following killing of Grogan', 'LevelGroganFortress05b.text': 'OPTIONAL (BATTLE) - Fight with panicking Insectoids escaping from collapsing mountain keep', 'LevelBlacksmithGilrock02.text': 'battle with Gilrock in blacksmithing shed'}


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
                assert node.get('type') == 'shop'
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
        for group in GROUPS:
            node = ET.fromstring(archive.read('com/aof/resource/conversation/' + group + '.xml'))
            assert not node.findall('.//commands')
            dialogue_counts[group] = check_fields(node, group, 'vampirehuntercampaign-conversations')
            for i, ref in enumerate(node.findall('.//trigger-ref')):
                target = ref.get('level') + '.' + ref.get('type')
                assert target in triggers and 'text' in triggers[target], target
                key = ref.get('level') + '.triggers.' + ref.get('type') + '.text'
                assert key in zh['vampirehuntercampaign'], key
                trigger_refs[group + '.' + str(i)] = dict(ref.attrib)
        assert sum(counts.values()) == 325
        assert sum(dialogue_counts.values()) == 250  # Includes 34 existing entries in seven groups.
        assert not empty and not trigger_refs
        assert boards == {'V06_Road_Bandits_I.brd': {'V06_DwarvenRogue_death': 1, 'V06_DwarvenWarrior_damage': 1, 'V06_DwarvenRogue_damage': 1, 'V06_DwarvenRogue_turn': 1}, 'V06_Road_Bandits_II.brd': {'V06_DwarvenRogue_death': 1, 'V06_DwarvenWarrior_damage': 1, 'V06_DwarvenRogue_damage': 1}, 'V11_Mine_Entrance_I.brd': {'V11_DwarfWarrior_damage': 2, 'V11_TeslaGunner_death': 2, 'V11_DwarfMine_activation': 9, 'V11_Gunner_death': 2, 'V11_DwarfWarrior_death': 3}, 'V12_Fungusoids_Tunnel.brd': {'V12_ElderFungusoid_death': 1, 'V12_Fungusoid_damage': 2, 'V12_Slime_death': 1, 'V12_Fungusoid_death': 2}, 'V13_Grogan_Fight.brd': {'V13_Grogan_death': 1, 'VXX_IronGolem_damage': 2, 'V13_IronGolem_death': 6, 'V13_IronGolem_turn': 6}, 'V14_Mine_Escape.brd': {'V14_InsectoidBrute_death': 2, 'V14_Insectoid_death': 4, 'V14_InsectoidHunter_damage': 2}, 'V22_Gilrock_Workshop.brd': {'V22_Gilrock_turn': 1, 'V22_Gilrock_damage': 1}}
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
        assert set(GROUPS) == set(refs) | {g for b in boards.values() for g in b}
        choices = {k: v for k, v in triggers.items() if '.on-select-' in k}
        tasks = {k: v for k, v in triggers.items() if '.on-battle-task-' in k}
        assert len(choices) == 4 and len(tasks) == 10

        def cmds(key):
            return [c['command'] for c in commands[key]]

        expected_tasks = [
            ('LevelGroganRoadBandits02', 1, 8, 'battle-over', 'true', 'give-items-direct ImprovedLifePotionItem ImprovedLifePotionItem'),
            ('LevelGroganTavernRogues01', 1, 10, 'battle-over', 'true', 'give-gold 1000'),
            ('LevelGrogan02', 1, 10, 'battle-enemy-type-dwarfteslagunner-count', '0', 'give-item FireStoneItem'),
            ('LevelGrogan02', 2, 16, 'battle-over', 'true', 'give-gold 1000'),
            ('LevelGrogan05', 1, 12, 'battle-over', 'true', 'give-item HelmetOfHasteItem'),
            ('LevelGrogan05', 2, 8, 'battle-over', 'true', 'give-item ArmorOfHasteItem'),
            ('LevelGroganFortress02', 1, 10, 'battle-over', 'true', 'give-item DiamondItem'),
            ('LevelGroganFortress05b', 1, 12, 'battle-over', 'true', 'give-items-direct RubyItem RubyItem'),
            ('LevelBlacksmithGilrock02', 1, 8, 'battle-enemy-type-dwarflord-count', '0', 'give-items-direct GoldBarItem GoldBarItem GoldBarItem'),
            ('LevelBlacksmithGilrock02', 2, 4, 'battle-enemy-type-anvil-count', '0', 'give-items-direct HammerOfStrengthItem')]
        for level, index, turn, variable, value, reward in expected_tasks:
            key = f'{level}.on-battle-task-{index}'
            assert tasks[key]['condition'] == "(${" + variable + "}=='" + value + "')AND(${battle-turn-number}LESS_EQUAL_" + str(turn) + ")"
            assert cmds(key) == [reward]
            assert f'第{turn}回合结束前' in zh['vampirehuntercampaign'][key.replace('.on-', '.triggers.on-') + '.text']
        for i, dest in [(1, '08'), (2, '04'), (3, '05'), (4, '06')]:
            key = f'LevelGroganFortress03.on-select-{i}'
            assert cmds(key) == ['goto LevelGroganFortress' + dest]
            if i > 1:
                assert choices[key]['executions-limit'] == '1'
        assert cmds('LevelGroganFortress04.on-exit') == ['give-item MechanicHeartItem',
            'set-val vampirehunter-campaign-clue-MechanicHeart-counter 1',
            'play-conversation VXX_Clue_gain true', 'goto LevelGroganFortress03']
        assert cmds('LevelGroganFortress06.on-exit') == ['give-unit-permanent-wound * 3',
            'play-conversation VXX_GroganFortress_wounds', 'goto LevelGroganFortress03']
        assert cmds('LevelGroganFortress08.on-exit') == ['lock-level LevelGroganTavernRogues01',
            'lock-level LevelGroganRoadBandits01', 'set-val vampirehunter-campaign-quest-grogan-state 9',
            'play-conversation VXX_NextClue_info', 'goto-world-map']
        assert cmds('LevelBlacksmithGilrock01.on-exit') == ['lock-level *', 'clear-units-cache A',
            'add-units-cache A * true', 'remove-units-but-heroes * false', 'goto LevelBlacksmithGilrock02']
        blacksmith_exit = ['give-unit-experience * 100', 'retrieve-units-cache A',
                          'clear-units-cache A', 'goto LevelBlacksmithGilrock03']
        assert cmds('LevelBlacksmithGilrock02.on-win') == cmds('LevelBlacksmithGilrock02.on-lose') == blacksmith_exit
        assert cmds('LevelBlacksmithGilrock03.on-exit') == ['unlock-level LevelBlacksmithGilrock04',
            'give-item HandCannonPistolItem', 'goto-world-map']
        assert commands['LevelBlacksmithGilrock04.on-init'] == [
            {'command': 'play-conversation VXX_Gilrock_Gunther_welcome',
             'condition': "(${hero-Angela-type}!='')AND(${hero-Gunther-type}!='')"}]
        for level in ['LevelGrogan02', 'LevelGrogan05', 'LevelGroganFortress02', 'LevelGroganFortress05b']:
            assert cmds(level + '.on-lose') == ['goto LevelDefeatGrogan']
        assert cmds('LevelDefeatGrogan.on-exit') == ['unlock-achievement BattleLostAchievement', 'end-game']
        assert nodes['LevelDefeatGrogan'].findtext('save-game-disabled') == 'true'
        assert set(follow_ups) == {'LevelKnightInDistress01'}
        report = {'source_sha256': hashes, 'new_content_entries': 541,
                  'new_level_entries': 325, 'new_dialogue_entries': 216,
                  'existing_entries_in_checked_groups': 34,
                  'level_counts': counts, 'dialogue_counts': dialogue_counts,
                  'text_free_levels': empty, 'triggers': triggers, 'choices': choices,
                  'battle_tasks': tasks, 'dialogue_trigger_references': trigger_refs,
                  'board_dialogue_name_occurrences': boards, 'explicit_dialogue_references': refs,
                  'follow_up_destinations_outside_batch': follow_ups, 'dynamic_exits': dynamic_exits,
                  'images': images, 'flags': flags,
                  'excluded_internal_fields': list(INTERNAL),
                  'source_only_keys_in_scope': [],
                  'limits': ['The newly unlocked Knight in Distress storyline remains outside this batch.',
                             'The blacksmith victory and defeat exits are identical; fixed aftermath prose is preserved.',
                             'Road-bandit task text says all Dwarves; the condition tests battle-over. Blacksmith task 1 tests the enemy dwarf-lord count.',
                             'The upper-fortress wound command is recorded without assuming target selection or injury multiplicity at runtime.',
                             'Static checks do not establish runtime battle outcomes, task timing or layout.'],
                  'installed': False, 'in_game_test': False}
    (ROOT / 'inspection/vampirehunter-batch4-xml-validation.json').write_bytes((json.dumps(report, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
    print(json.dumps({'new_entries': 541, 'xml_nodes': len(LEVELS), 'checked_groups': len(GROUPS),
                      'choices': len(choices), 'trigger_refs': len(trigger_refs), 'images': len(images),
                      'flags': len(flags), 'follow_ups': follow_ups}, ensure_ascii=False))


if __name__ == '__main__':
    main()
