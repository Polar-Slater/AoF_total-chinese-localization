"""Audit the full Yazgut storyline, optional investigation and linked dialogue."""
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
LEVELS = ['LevelYazgut01', 'LevelYazgut02', 'LevelYazgut03', 'LevelYazgutSwampMonsters01', 'LevelYazgutSwampMonsters02', 'LevelYazgutSwampMonsters03', 'LevelYazgutSwampMonsters04', 'LevelYazgutOrcsFort01', 'LevelYazgutOrcsFort02', 'LevelYazgutOrcsFort03', 'LevelYazgutOrcsFort04', 'LevelYazgutOrcsFort05', 'LevelDefeatYazgut']
GROUPS = ['V08_Angela_battle', 'V08_Orc_death', 'V08_Wight_turn', 'V09_Nazell_damage', 'V09_SwampBeast_damage', 'V09_SwampBeast_death', 'V10_Angela_damage', 'V10_GoblinWolfRider_damage', 'V10_Warg_death', 'V10_Wolf_damage', 'V10_Wolf_death', 'V10_Yazgut_death', 'VXX_Angela_damage', 'VXX_Angela_impatient', 'VXX_Clue_gain', 'VXX_Franky_damage', 'VXX_IronGolem_damage', 'VXX_Nazell_damage', 'VXX_NextClue_info', 'VXX_OrcsFort_GolemPiece_info']
INTERNAL = {'LevelYazgut02.text': 'STORY BATTLE - Orc gang VS Undead Horde', 'LevelYazgutSwampMonsters03.text': 'STORY BATTLE - Swamp Beast in swamp', 'LevelYazgutOrcsFort02.text': 'STORY BATTLE - Angry Orc Soldiers in wrecked fort. Iron Golem is fighing Yazgut', 'LevelYazgutOrcsFort04.text': 'OPTIONAL (BATTLE) - Wargs'}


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
        assert sum(counts.values()) == 176
        assert sum(dialogue_counts.values()) == 140  # Includes 18 existing reaction entries.
        assert not empty and not trigger_refs
        assert boards == {'V08_Disturbed_Graves.brd': {'V08_Orc_death': 3, 'V08_Wight_turn': 1}, 'V09_Swamp_Monsters.brd': {'V09_SwampBeast_damage': 5, 'V09_SwampBeast_death': 2}, 'V10_Orc_Fort_I.brd': {'V10_Yazgut_death': 1, 'V10_Warg_death': 2, 'VXX_IronGolem_damage': 2}, 'V10_Orc_Fort_II.brd': {'V10_Wolf_death': 3, 'V10_Warg_death': 1, 'V10_Wolf_damage': 1, 'V10_GoblinWolfRider_damage': 2}}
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
        assert len(choices) == 2 and len(tasks) == 6

        def cmds(key):
            return [c['command'] for c in commands[key]]

        deadlines = [
            ('LevelYazgut02.on-battle-task-1', 12, 'SwampMaceItem', 'battle-team-Greenskins-unit-count'),
            ('LevelYazgut02.on-battle-task-2', 12, 'UndeadBaneItem', 'battle-team-Undead-unit-count'),
            ('LevelYazgutSwampMonsters03.on-battle-task-1', 10, 'SpriteStonesItem', 'battle-enemy-type-swampbeast-count')]
        for key, turn, reward, unit_count in deadlines:
            assert tasks[key]['condition'] == "(${" + unit_count + "}=='0')AND(${battle-turn-number}LESS_EQUAL_" + str(turn) + ")"
            assert cmds(key) == ['give-item ' + reward]
            assert f'第{turn}回合结束前' in zh['vampirehuntercampaign'][key.replace('.on-', '.triggers.on-') + '.text']
        key = 'LevelYazgutOrcsFort04.on-battle-task-1'
        assert tasks[key]['condition'] == "(${battle-over}=='true')AND(${battle-turn-number}LESS_EQUAL_12)"
        assert cmds(key) == ['give-items-direct GoldBarItem GoldBarItem']
        assert zh['vampirehuntercampaign'][key.replace('.on-', '.triggers.on-') + '.text'] == '2块金锭：第12回合结束前赢得战斗'
        for i, left, right in [(1, '!=', '=='), (2, '==', '!=')]:
            key = f'LevelYazgutOrcsFort02.on-battle-task-{i}'
            assert tasks[key]['condition'] == "(${battle-team-Iron_Killer-unit-count}" + left + "'0')AND(${battle-team-Greenskins-unit-count}" + right + "'0')"
            assert cmds(key) == ['give-gold 100']
        exit_key = 'LevelYazgutOrcsFort03.on-select-1'
        stay_key = 'LevelYazgutOrcsFort03.on-select-2'
        assert cmds(exit_key) == ['set-val vampirehunter-campaign-quest-yazgut-state 9',
                                 'play-conversation VXX_NextClue_info', 'goto-world-map']
        assert cmds(stay_key) == ['set-val vampirehunter-campaign-quest-yazgut-state 9', 'goto LevelYazgutOrcsFort04']
        assert commands['LevelYazgutOrcsFort05.on-exit'] == [
            {'command': 'play-conversation VXX_OrcsFort_GolemPiece_info', 'condition': "${vampirehunter-campaign-quest-grogan-state}=='1'"},
            {'command': 'set-val vampirehunter-campaign-clue-GolemPiece-counter 1', 'condition': None},
            {'command': 'play-conversation VXX_Clue_gain true', 'condition': None},
            {'command': 'goto-world-map', 'condition': None}]
        for level in ['LevelYazgutSwampMonsters03', 'LevelYazgutOrcsFort02', 'LevelYazgutOrcsFort04']:
            assert cmds(level + '.on-lose') == ['goto LevelDefeatYazgut']
        assert cmds('LevelDefeatYazgut.on-exit') == ['unlock-achievement BattleLostAchievement', 'end-game']
        assert nodes['LevelDefeatYazgut'].findtext('save-game-disabled') == 'true'
        assert 'ask-for-review' in cmds('LevelYazgutSwampMonsters04.on-exit')
        assert set(follow_ups) == {'LevelBlacksmithGilrock01'}
        report = {'source_sha256': hashes, 'new_content_entries': 298,
                  'new_level_entries': 176, 'new_dialogue_entries': 122,
                  'existing_reaction_entries_in_checked_groups': 18,
                  'level_counts': counts, 'dialogue_counts': dialogue_counts,
                  'text_free_levels': empty, 'triggers': triggers, 'choices': choices,
                  'battle_tasks': tasks, 'dialogue_trigger_references': trigger_refs,
                  'board_dialogue_name_occurrences': boards, 'explicit_dialogue_references': refs,
                  'follow_up_destinations_outside_batch': follow_ups, 'dynamic_exits': dynamic_exits,
                  'images': images, 'flags': flags,
                  'excluded_internal_fields': list(INTERNAL),
                  'source_only_keys_in_scope': [],
                  'limits': ['The newly unlocked blacksmith storyline remains outside this batch.',
                             'Both fort choices complete the Yazgut quest; only the investigation path sets the GolemPiece clue.',
                             'The review command is preserved; it does not diagnose the historical review-dialogue warning.',
                             'Static checks do not establish runtime battle outcomes, task timing or layout.'],
                  'installed': False, 'in_game_test': False}
    (ROOT / 'inspection/vampirehunter-batch3-xml-validation.json').write_bytes((json.dumps(report, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
    print(json.dumps({'new_entries': 298, 'xml_nodes': len(LEVELS), 'checked_groups': len(GROUPS),
                      'choices': len(choices), 'trigger_refs': len(trigger_refs), 'images': len(images),
                      'flags': len(flags), 'follow_ups': follow_ups}, ensure_ascii=False))


if __name__ == '__main__':
    main()
