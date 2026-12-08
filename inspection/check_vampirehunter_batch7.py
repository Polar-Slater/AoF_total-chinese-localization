"""Audit Forest Treasure, its tavern entrance and linked battle dialogue."""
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
LEVELS = ['LevelForestTreasure01', 'LevelForestTreasure02']
GROUPS = ['V07_Ent_damage', 'V07_Ent_death', 'VXX_Angela_damage', 'VXX_Angela_impatient', 'VXX_Franky_damage', 'VXX_Nazell_damage']
PRELUDE = ['VXX_Tavern_ForestTreasure_info']
INTERNAL = {'LevelForestTreasure02.text': 'OPTIONAL (BATTLE) - Forest Folk treasure trap'}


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
        assert sum(counts.values()) == 31
        assert sum(dialogue_counts[g] for g in GROUPS) == 34  # 16 new, 18 existing.
        assert dialogue_counts[PRELUDE[0]] == 20  # Already translated in batch 2.
        assert not empty and not trigger_refs
        assert boards == {'V07_Forest_Treasure.brd': {'V07_Ent_death': 2, 'V07_Ent_damage': 16}}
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

        assert cmds('LevelForestTreasure01.on-exit') == ['lock-level *', 'goto LevelForestTreasure02']
        assert cmds('LevelForestTreasure02.on-init') == [
            'give-unit-attribute Angela ConversationOnDamage,VXX_Angela_damage',
            'give-unit-attribute Nazell ConversationOnDamage,VXX_Nazell_damage',
            'give-unit-attribute Franky ConversationOnDamage,VXX_Franky_damage,4',
            'give-unit-attribute Angela ConversationOnTurn,VXX_Angela_impatient,32']
        assert cmds('LevelForestTreasure02.on-win') == ['give-unit-experience * 100', 'goto-world-map']
        assert cmds('LevelForestTreasure02.on-lose') == ['goto ${defeat-level-name}']
        assert tasks['LevelForestTreasure02.on-battle-task-1']['condition'] == "(${battle-enemy-type-ent-count}=='0')AND(${battle-turn-number}LESS_EQUAL_10)"
        assert cmds('LevelForestTreasure02.on-battle-task-1') == ['give-item MaulOfStrengthItem']
        assert '第10回合结束前' in zh['vampirehuntercampaign']['LevelForestTreasure02.triggers.on-battle-task-1.text']
        assert tasks['LevelForestTreasure02.on-battle-task-2']['condition'] == "(${battle-over}=='true')AND(${battle-turn-number}LESS_EQUAL_14)"
        assert cmds('LevelForestTreasure02.on-battle-task-2') == ['give-items-direct RubyItem RubyItem RubyItem']
        assert '第14回合结束前' in zh['vampirehuntercampaign']['LevelForestTreasure02.triggers.on-battle-task-2.text']
        assert not follow_ups and not images
        external_routes = {}
        for name, node in nodes.items():
            if name in LEVELS:
                continue
            for trigger in node.findall('triggers'):
                for command in trigger.findall('commands'):
                    if 'ForestTreasure' in (command.text or ''):
                        external_routes.setdefault(name + '.' + trigger.get('type'), []).append(
                            {'command': command.text.strip(), 'condition': command.get('condition')})
        condition = "(${vampirehunter-campaign-quest-forest-treasure-counter}=='3')"
        assert external_routes == {'LevelBrassShieldInn01b.on-select-4': [
            {'command': 'play-conversation VXX_Tavern_ForestTreasure_info', 'condition': condition},
            {'command': 'unlock-level LevelForestTreasure01', 'condition': condition}],
            'LevelChurchReturn06.on-exit': [{'command': 'lock-level LevelForestTreasure01', 'condition': None}]}
        tavern = nodes['LevelBrassShieldInn01b'].find("triggers[@type='on-select-4']")
        assert tavern.get('condition') == '${gold}GREATER_EQUAL_100'
        entry_commands = [c.text.strip() for c in tavern.findall('commands')]
        assert entry_commands[:2] == ['give-gold -100',
            'set-val vampirehunter-campaign-quest-forest-treasure-counter (parseInt(${vampirehunter-campaign-quest-forest-treasure-counter})||0)+1']
        assert 'LevelBrassShieldInn01b.triggers.on-select-4.text' in zh['vampirehuntercampaign']
        report = {'source_sha256': hashes, 'new_content_entries': 47,
                  'new_level_entries': 31, 'new_dialogue_entries': 16,
                  'existing_entries_in_checked_groups': 18, 'existing_prelude_entries_checked': 20,
                  'external_route_commands': external_routes,
                  'level_counts': counts, 'dialogue_counts': dialogue_counts,
                  'text_free_levels': empty, 'triggers': triggers, 'choices': choices,
                  'battle_tasks': tasks, 'dialogue_trigger_references': trigger_refs,
                  'board_dialogue_name_occurrences': boards, 'explicit_dialogue_references': refs,
                  'follow_up_destinations_outside_batch': follow_ups, 'dynamic_exits': dynamic_exits,
                  'images': images, 'flags': flags,
                  'excluded_internal_fields': list(INTERNAL),
                  'source_only_keys_in_scope': [],
                  'limits': ['The already translated tavern prelude remains outside new-entry counts.',
                             'Victory returns directly to the world map; no separate outcome story is present in this route.',
                             'The later ChurchReturn06 lock command is checked as an external reference; that story remains outside this batch.',
                             'Static checks do not establish chest contents, task timing, dynamic defeat routing or layout.'],
                  'installed': False, 'in_game_test': False}
    (ROOT / 'inspection/vampirehunter-batch7-xml-validation.json').write_bytes((json.dumps(report, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
    print(json.dumps({'new_entries': 47, 'xml_nodes': len(LEVELS), 'checked_groups': len(GROUPS) + len(PRELUDE),
                      'choices': len(choices), 'trigger_refs': len(trigger_refs), 'images': len(images),
                      'flags': len(flags), 'follow_ups': follow_ups}, ensure_ascii=False))


if __name__ == '__main__':
    main()
