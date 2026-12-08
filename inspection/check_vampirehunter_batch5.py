"""Audit Balbus capture, escape, pursuit, rescue choices and coastal clue."""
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
LEVELS = ['LevelBalbus01', 'LevelBalbus02', 'LevelBalbus03', 'LevelBalbus03b', 'LevelBalbus04', 'LevelBalbus05', 'LevelBalbusHarpy01', 'LevelBalbusHarpy02', 'LevelBalbusHarpy03', 'LevelBalbusHarpy04', 'LevelBalbusHarpy05', 'LevelBalbusButterportBeach01', 'LevelDefeatBalbus']
GROUPS = ['V15_Balbus_damage', 'V15_Clodius_death', 'V15_Cyclops_activation', 'V15_Items_unequipped', 'V15_Nonus_damage', 'V15_Ursus_death', 'V16_Balbus_damage', 'V16_Fury_death', 'V16_Harpy_death', 'V17_Angela_damage', 'V17_Balbus_damage', 'V17_BlackDragon_damage', 'VXX_Angela_damage2', 'VXX_Angela_impatient', 'VXX_Clue_gain', 'VXX_Franky_damage', 'VXX_Nazell_damage2', 'VXX_NextClue_info']
PRELUDE = ['VXX_Tavern_Balbus_info', 'VXX_Tavern_Balbus_warning', 'VXX_Tavern_Balbus_capture_select']
INTERNAL = {'LevelBalbus04.text': "STORY BATTLE - Balbus's Cyclops gang at midnight", 'LevelBalbusHarpy02.text': 'STORY BATTLE - Harpy den', 'LevelBalbusHarpy04.text': 'OPTIONAL (BATTLE) - Fight off the Black Dragon to rescue Balbus'}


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
        assert sum(counts.values()) == 187  # Includes two existing capture choices.
        assert sum(dialogue_counts[g] for g in GROUPS) == 112  # 80 new, 32 existing.
        assert sum(dialogue_counts[g] for g in PRELUDE) == 51  # Already translated in batch 2.
        assert empty == ['LevelBalbus03b']
        assert len(trigger_refs) == 2
        assert boards == {'V15_Balbus_Ambush.brd': {'V15_Clodius_death': 1, 'V15_Ursus_death': 1, 'V15_Cyclops_activation': 1, 'V15_Balbus_damage': 1, 'V15_Nonus_damage': 1}, 'V16_Harpy_Den.brd': {'V16_Harpy_death': 3, 'V16_Balbus_damage': 1, 'V16_Fury_death': 3}, 'V17_Dragon_Cave.brd': {'V17_Balbus_damage': 1, 'V17_BlackDragon_damage': 1}}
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
        assert len(choices) == 4 and len(tasks) == 4

        def cmds(key):
            return [c['command'] for c in commands[key]]

        expected_tasks = [
            ('LevelBalbus04', 1, 8, 'battle-enemy-type-cyclopswar-count', '0', 'give-items-direct AssassinArmorItem AssassinHelmetItem'),
            ('LevelBalbus04', 2, 12, 'battle-over', 'true', 'give-item InvulnerabilityPotionItem'),
            ('LevelBalbusHarpy02', 1, 8, 'battle-over', 'true', 'give-gold 1000'),
            ('LevelBalbusHarpy02', 2, 12, 'battle-over', 'true', 'give-gold 500')]
        for level, index, turn, variable, value, reward in expected_tasks:
            key = f'{level}.on-battle-task-{index}'
            assert tasks[key]['condition'] == "(${" + variable + "}=='" + value + "')AND(${battle-turn-number}LESS_EQUAL_" + str(turn) + ")"
            assert cmds(key) == [reward]
            assert f'第{turn}回合结束前' in zh['vampirehuntercampaign'][key.replace('.on-', '.triggers.on-') + '.text']
        for i in [1, 2]:
            assert cmds(f'LevelBalbus01.on-select-{i}') == ['goto LevelBalbus02']
        assert choices['LevelBalbus01.on-select-2']['condition'] == "${debug}=='true'"
        assert choices['LevelBalbus01.on-select-2']['hidden-when-disabled'] == 'true'
        assert cmds('LevelBalbus02.on-exit') == ['change-gui-style seapeople', 'goto LevelBalbus03']
        assert cmds('LevelBalbus03.on-exit') == ['unequip-items *', 'give-item LifePotionItem 3 true',
            'give-item MagicPotionItem 2 true', 'goto LevelBalbus03b']
        assert nodes['LevelBalbus03b'].findtext('unit-upgrade-level') == '0'
        assert cmds('LevelBalbus03b.on-init') == ['play-conversation V15_Items_unequipped true']
        assert cmds('LevelBalbus03b.on-exit') == ['goto LevelBalbus04']
        assert cmds('LevelBalbus04.on-win') == ['change-gui-style', 'give-unit-experience * 80', 'goto LevelBalbus05']
        assert cmds('LevelBalbus04.on-lose') == ['change-gui-style', 'goto LevelDefeatBalbus']
        assert cmds('LevelBalbus05.on-exit') == ['unlock-level LevelBalbusHarpy01', 'goto-world-map']
        assert cmds('LevelBalbusHarpy01.on-exit') == ['lock-level *', 'goto LevelBalbusHarpy02']
        assert cmds('LevelBalbusHarpy02.on-win') == ['give-unit-experience * 60', 'goto LevelBalbusHarpy03']
        assert cmds('LevelBalbusHarpy02.on-lose') == ['goto ${defeat-level-name}']
        assert cmds('LevelBalbusHarpy03.on-select-1') == ['goto-world-map']
        assert cmds('LevelBalbusHarpy03.on-select-2') == ['goto LevelBalbusHarpy04']
        assert cmds('LevelBalbusHarpy04.on-win') == ['give-unit-experience * 200', 'give-item DragonScalesItem 3', 'goto LevelBalbusHarpy05']
        assert cmds('LevelBalbusHarpy04.on-lose') == ['goto LevelDefeatBalbus']
        assert cmds('LevelBalbusHarpy05.on-exit') == ['unlock-level LevelBalbusButterportBeach01',
            'set-val vampirehunter-campaign-quest-balbus-state 9', 'give-item SniperPistolItem',
            'play-conversation VXX_NextClue_info', 'goto-world-map']
        assert cmds('LevelBalbusButterportBeach01.on-exit') == ['lock-level *',
            'set-val vampirehunter-campaign-clue-CrulIsland-counter 1', 'play-conversation VXX_Clue_gain true', 'goto-world-map']
        assert cmds('LevelDefeatBalbus.on-exit') == ['unlock-achievement BattleLostAchievement', 'end-game']
        assert nodes['LevelDefeatBalbus'].findtext('save-game-disabled') == 'true'
        assert not follow_ups

        # Recheck the already translated tavern entry without expanding this batch's level count.
        tavern = {n.get('type'): n for n in nodes['LevelBrassShieldInn01b'].findall('triggers')}
        prelude_commands = {key: [{'command': c.text.strip(), 'condition': c.get('condition')}
                                  for c in tavern[key].findall('commands')]
                            for key in ['on-init', 'on-day', 'on-select-14']}
        condition = "(${vampirehunter-campaign-quest-balbus-state}=='1')AND(${vampirehunter-campaign-quest-yazgut-state}=='9')AND(${vampirehunter-campaign-quest-grogan-state}=='9')"
        assert prelude_commands['on-init'][1:] == [
            {'command': 'play-conversation VXX_Tavern_Balbus_warning', 'condition': condition},
            {'command': 'set-val vampirehunter-campaign-quest-balbus-state 2', 'condition': condition}]
        assert tavern['on-day'].get('condition') == "(${vampirehunter-campaign-quest-balbus-state}=='2')AND(${random}%11==0)"
        assert tavern['on-day'].get('executions-limit') == '1'
        assert prelude_commands['on-day'] == [{'command': 'play-conversation VXX_Tavern_Balbus_capture_select true', 'condition': None}]
        assert prelude_commands['on-select-14'][0]['command'] == 'play-conversation VXX_Tavern_Balbus_info true'
        report = {'source_sha256': hashes, 'new_content_entries': 265,
                  'new_level_entries': 185, 'new_dialogue_entries': 80,
                  'existing_entries_in_checked_groups': 32, 'existing_prelude_entries_checked': 51,
                  'existing_level_entries_checked': 2, 'prelude_commands': prelude_commands,
                  'level_counts': counts, 'dialogue_counts': dialogue_counts,
                  'text_free_levels': empty, 'triggers': triggers, 'choices': choices,
                  'battle_tasks': tasks, 'dialogue_trigger_references': trigger_refs,
                  'board_dialogue_name_occurrences': boards, 'explicit_dialogue_references': refs,
                  'follow_up_destinations_outside_batch': follow_ups, 'dynamic_exits': dynamic_exits,
                  'images': images, 'flags': flags,
                  'excluded_internal_fields': list(INTERNAL),
                  'source_only_keys_in_scope': [],
                  'limits': ['The first camp task checks the enemy cyclopswar count; the source label names Balbus.',
                             'The dragon loss routes to the Balbus gang defeat narrative (REP-017); scripts and source meaning are preserved.',
                             'The equipment prompt is translated; unequip target scope and item restoration at runtime are not established.',
                             'The two Harpy task thresholds may both be satisfied by an early win; reward accumulation is runtime-untested.',
                             'Static checks do not establish capture timing, battle outcomes, branch return behavior or layout.'],
                  'installed': False, 'in_game_test': False}
    (ROOT / 'inspection/vampirehunter-batch5-xml-validation.json').write_bytes((json.dumps(report, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
    print(json.dumps({'new_entries': 265, 'xml_nodes': len(LEVELS), 'checked_groups': len(GROUPS) + len(PRELUDE),
                      'choices': len(choices), 'trigger_refs': len(trigger_refs), 'images': len(images),
                      'flags': len(flags), 'follow_ups': follow_ups}, ensure_ascii=False))


if __name__ == '__main__':
    main()
