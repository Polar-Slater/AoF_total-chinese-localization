"""Audit Knight in Distress, Red Castle visit and linked battle dialogue."""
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
LEVELS = ['LevelKnightInDistress01', 'LevelKnightInDistress02', 'LevelKnightInDistress03', 'LevelKnightInDistressRedCastle01', 'LevelKnightInDistressRedCastle02', 'LevelKnightInDistressRedCastle03']
GROUPS = ['V21_BlackOrc_death', 'V21_Percival_damage', 'V21_Percival_death', 'VXX_Angela_damage3', 'VXX_Angela_impatient', 'VXX_Clue_gain', 'VXX_Franky_damage', 'VXX_Nazell_damage3']
INTERNAL = {'LevelKnightInDistress02.text': 'OPTIONAL BATTLE - Sir Percival + heroes vs. orcs'}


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
        assert sum(counts.values()) == 171
        assert sum(dialogue_counts.values()) == 46  # Includes 12 existing entries in three groups.
        assert not empty and not trigger_refs
        assert boards == {'V21_Knight_In_Distress.brd': {'V21_Percival_death': 1, 'V21_BlackOrc_death': 3, 'V21_Percival_damage': 1}}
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
        assert not choices and len(tasks) == 2

        def cmds(key):
            return [c['command'] for c in commands[key]]

        assert cmds('LevelKnightInDistress01.on-exit') == ['lock-level *', 'goto LevelKnightInDistress02']
        assert cmds('LevelKnightInDistress02.on-init') == [
            'give-unit-attribute Angela ConversationOnDamage,VXX_Angela_damage3',
            'give-unit-attribute Nazell ConversationOnDamage,VXX_Nazell_damage3',
            'give-unit-attribute Franky ConversationOnDamage,VXX_Franky_damage,4',
            'give-unit-attribute Angela ConversationOnTurn,VXX_Angela_impatient,32']
        assert cmds('LevelKnightInDistress02.on-win') == ['give-unit-experience * 80',
            'remove-units Percival false', 'goto LevelKnightInDistress03']
        assert cmds('LevelKnightInDistress02.on-lose') == ['goto ${defeat-level-name}']
        assert tasks['LevelKnightInDistress02.on-battle-task-1']['condition'] == "(${battle-enemy-race-Orcs-count}=='0')AND((parseInt(${battle-turn-number})||0)LESS_EQUAL_8)"
        assert cmds('LevelKnightInDistress02.on-battle-task-1') == ['give-item KnightsMaceItem']
        assert '第8回合结束前' in zh['vampirehuntercampaign']['LevelKnightInDistress02.triggers.on-battle-task-1.text']
        assert tasks['LevelKnightInDistress02.on-battle-task-2']['condition'] == "(${battle-over}=='true')AND(${battle-turn-number}LESS_EQUAL_12)"
        assert cmds('LevelKnightInDistress02.on-battle-task-2') == ['give-gold 1000']
        assert '第12回合结束前' in zh['vampirehuntercampaign']['LevelKnightInDistress02.triggers.on-battle-task-2.text']
        assert cmds('LevelKnightInDistress03.on-exit') == ['unlock-level LevelKnightInDistressRedCastle01', 'goto-world-map']
        assert cmds('LevelKnightInDistressRedCastle01.on-exit') == ['lock-level *', 'goto LevelKnightInDistressRedCastle02']
        assert cmds('LevelKnightInDistressRedCastle02.on-exit') == ['goto LevelKnightInDistressRedCastle03']
        assert cmds('LevelKnightInDistressRedCastle03.on-exit') == ['set-val vampirehunter-campaign-clue-DemonicTongue-counter 1',
            'play-conversation VXX_Clue_gain true', 'goto-world-map']
        assert not follow_ups and not images
        assert flags == ['V21_BlackOrc_death.conversations.1.ignore-dead', 'V21_BlackOrc_death.conversations.4.ignore-dead', 'V21_Percival_damage.conversations.1.ignore-dead']
        # Entrance and later lock commands are checked without counting their already translated or future story text.
        external_routes = {}
        for name, node in nodes.items():
            if name in LEVELS:
                continue
            for trigger in node.findall('triggers'):
                for command in trigger.findall('commands'):
                    if 'KnightInDistress' in (command.text or ''):
                        external_routes.setdefault(name + '.' + trigger.get('type'), []).append(command.text.strip())
        assert external_routes == {'LevelGrogan06.on-exit': ['unlock-level LevelKnightInDistress01'],
            'LevelChurchReturn06.on-exit': ['lock-level LevelKnightInDistress01', 'lock-level LevelKnightInDistressRedCastle01']}
        report = {'source_sha256': hashes, 'new_content_entries': 205,
                  'new_level_entries': 171, 'new_dialogue_entries': 34,
                  'existing_entries_in_checked_groups': 12, 'external_route_commands': external_routes,
                  'level_counts': counts, 'dialogue_counts': dialogue_counts,
                  'text_free_levels': empty, 'triggers': triggers, 'choices': choices,
                  'battle_tasks': tasks, 'dialogue_trigger_references': trigger_refs,
                  'board_dialogue_name_occurrences': boards, 'explicit_dialogue_references': refs,
                  'follow_up_destinations_outside_batch': follow_ups, 'dynamic_exits': dynamic_exits,
                  'images': images, 'flags': flags,
                  'excluded_internal_fields': list(INTERNAL),
                  'source_only_keys_in_scope': [],
                  'limits': ['The Percival death-named group describes resting; its key and source meaning are preserved.',
                             'Victory removes the Percival unit and continues the fixed dinner story; this does not establish runtime death or recruitment behavior.',
                             'The dinner offer of 100 then 10 gold is dialogue, not a scripted gold reward.',
                             'The later ChurchReturn06 lock commands are checked as external references; that story remains outside this batch.',
                             'Static checks do not establish task timing, dynamic defeat routing or layout.'],
                  'installed': False, 'in_game_test': False}
    (ROOT / 'inspection/vampirehunter-batch6-xml-validation.json').write_bytes((json.dumps(report, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
    print(json.dumps({'new_entries': 205, 'xml_nodes': len(LEVELS), 'checked_groups': len(GROUPS),
                      'choices': len(choices), 'trigger_refs': len(trigger_refs), 'images': len(images),
                      'flags': len(flags), 'follow_ups': follow_ups}, ensure_ascii=False))


if __name__ == '__main__':
    main()
