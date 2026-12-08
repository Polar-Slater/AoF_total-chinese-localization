"""Audit grave robbers and the complete tavern investigation hub against game XML."""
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
LEVELS = '''LevelGraveRobbers01 LevelGraveRobbers02 LevelGraveRobbers03
LevelBrassShieldInn01 LevelBrassShieldInn01b LevelBrassShieldInnFirePistol
LevelBrassShieldInn02 LevelBalbus01'''.split()
GROUPS = '''V05_CornishTreasure_death V05_Goblin_death V05_Orc_damage V05_Orc_death
VXX_Angela_damage VXX_Angela_impatient VXX_Franky_damage VXX_Nazell_damage
VXX_Nazell_elementals VXX_TavernShop_enter VXX_Tavern_Balbus_capture_select
VXX_Tavern_Balbus_info VXX_Tavern_Balbus_warning VXX_Tavern_FifthCrimeLord_info
VXX_Tavern_FirePistol_fail VXX_Tavern_FirePistol_gain VXX_Tavern_FirePistol_select
VXX_Tavern_ForestTreasure_info VXX_Tavern_Graverobbers_info VXX_Tavern_Grogan_info
VXX_Tavern_Indulf_info VXX_Tavern_IronFive_info VXX_Tavern_Yazgut_info
VXX_Tavern_enter VXX_Tavern_round VXX_Tavern_round_gain'''.split()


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
            if prefix == 'LevelGraveRobbers02':
                assert node.get('type') == 'battle'
                assert fields.pop('LevelGraveRobbers02.text') == 'Orcs vs. Angela'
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
        assert sum(counts.values()) == 57
        assert sum(dialogue_counts.values()) == 290  # Includes 18 existing reaction entries.
        assert empty == ['LevelBrassShieldInn02']
        assert boards == {'V05_Grave_Diggers.brd': {'V05_CornishTreasure_death': 1,
                         'V05_Goblin_death': 2, 'V05_Orc_damage': 1, 'V05_Orc_death': 1}}
        assert len(trigger_refs) == 7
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
        assert len(choices) == 18 and len(tasks) == 1

        def cmds(key):
            return [c['command'] for c in commands[key]]

        task = 'LevelGraveRobbers02.on-battle-task-1'
        assert tasks[task]['condition'] == "(${battle-enemy-race-Goblins-count}=='0')AND(${battle-turn-number}LESS_EQUAL_8)"
        assert cmds(task) == ['give-item RingOfScholarItem']
        assert zh['vampirehuntercampaign'][task.replace('.on-', '.triggers.on-') + '.text'] == '学者戒指：第8回合结束前击杀所有地精'
        assert cmds('LevelGraveRobbers02.on-win') == ['give-unit-experience * 40', 'goto LevelGraveRobbers03']
        assert cmds('LevelGraveRobbers03.on-exit') == ['give-gold 1000',
            'set-val vampirehunter-campaign-quest-graverobbers-state 1',
            'play-conversation VXX_Nazell_elementals', 'goto-world-map']
        for i, gold in [(1, 200), (2, 500), (3, 1000), (4, 2000)]:
            key = f'LevelBrassShieldInnFirePistol.on-select-{i}'
            assert choices[key]['condition'] == '${gold}GREATER_EQUAL_' + str(gold)
            assert str(gold) in zh['vampirehuntercampaign'][key.replace('.on-', '.triggers.on-') + '.text']
            expected = (['play-conversation VXX_Tavern_FirePistol_fail true'] if i < 3 else
                        [f'give-gold -{gold} true', 'play-conversation VXX_Tavern_FirePistol_gain true', 'give-item FirePistolItem'])
            assert cmds(key) == expected + ['goto LevelBrassShieldInn01b']
        round_key = 'LevelBrassShieldInn01b.on-select-4'
        assert choices[round_key]['condition'] == '${gold}GREATER_EQUAL_100'
        assert cmds(round_key)[0] == 'give-gold -100'
        for count, command in [(3, 'unlock-level LevelForestTreasure01'), (5, 'give-item RubyItem'), (13, 'give-item DiamondItem')]:
            assert {'command': command, 'condition': "(${vampirehunter-campaign-quest-forest-treasure-counter}=='" + str(count) + "')"} in commands[round_key]
        assert cmds('LevelBrassShieldInn02.on-init') == ['play-conversation VXX_TavernShop_enter', 'give-item LifePotionItem 2']
        assert triggers['LevelBrassShieldInn02.on-init']['executions-limit'] == '1'
        assert cmds('LevelBalbus01.on-select-1') == cmds('LevelBalbus01.on-select-2') == ['goto LevelBalbus02']
        assert choices['LevelBalbus01.on-select-2']['condition'] == "${debug}=='true'"
        assert triggers['LevelBrassShieldInn01b.on-day']['condition'] == "(${vampirehunter-campaign-quest-balbus-state}=='2')AND(${random}%11==0)"
        assert triggers['LevelBrassShieldInn01b.on-day']['executions-limit'] == '1'
        report = {'source_sha256': hashes, 'new_content_entries': 329,
                  'new_level_entries': 57, 'new_dialogue_entries': 272,
                  'existing_reaction_entries_in_checked_groups': 18,
                  'level_counts': counts, 'dialogue_counts': dialogue_counts,
                  'text_free_levels': empty, 'triggers': triggers, 'choices': choices,
                  'battle_tasks': tasks, 'dialogue_trigger_references': trigger_refs,
                  'board_dialogue_name_occurrences': boards, 'explicit_dialogue_references': refs,
                  'follow_up_destinations_outside_batch': follow_ups, 'dynamic_exits': dynamic_exits,
                  'images': images, 'flags': flags,
                  'excluded_internal_fields': ['LevelGraveRobbers02.text'],
                  'source_only_keys_in_scope': [],
                  'limits': ['Full tavern hub is translated; later boss and forest-treasure stories remain outside this batch.',
                             'The two Balbus choices both lead to LevelBalbus02; the second is debug-only.',
                             'Static command checks do not establish random encounters, runtime behavior or layout.'],
                  'installed': False, 'in_game_test': False}
    (ROOT / 'inspection/vampirehunter-batch2-xml-validation.json').write_bytes((json.dumps(report, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
    print(json.dumps({'new_entries': 329, 'xml_nodes': len(LEVELS), 'checked_groups': len(GROUPS),
                      'choices': len(choices), 'trigger_refs': len(trigger_refs), 'images': len(images),
                      'flags': len(flags), 'follow_ups': follow_ups}, ensure_ascii=False))


if __name__ == '__main__':
    main()
