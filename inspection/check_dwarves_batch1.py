"""Audit Gilrock's introduction, sewer branches, Fin's arrival and the lost-brooch side quest."""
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
LEVELS = '''LevelSewers01 LevelSewers02 LevelSewers03 LevelSewers04a LevelSewers04b
LevelSewers04c LevelSewers05a LevelSewers05b LevelSewers06 LevelSewers07 LevelSewers08
LevelSewers09 LevelSewers10 LevelSewers11 LevelMageFin01 LevelSewersExtra01
LevelSewersExtra02 LevelSewersExtra03 LevelSewersExtra04 LevelDefeatSewers
LevelDefeatNecromancerSewer LevelDefeat'''.split()
GROUPS = '''D01_Rat_panic D02_RatOrZombie_damage D02_Slime_damage D03_Golem_damage
D03_Golem_death D03_Zombie_damage D04_ExplosiveBarrel_detonate D04_Necromancer_death
DXX_Gilrock_damage'''.split()
INTERNAL = {n + '.text' for n in '''LevelSewers02 LevelSewers05a LevelSewers05b
LevelSewers07 LevelSewers09 LevelSewersExtra03'''.split()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game', type=Path, required=True)
    args = parser.parse_args()
    with contextlib.redirect_stdout(io.StringIO()):
        build = runpy.run_path(str(ROOT / 'build_translation.py'))
    read = build['read_properties']
    source, zh, hashes = {}, {}, {}
    with ZipFile(args.game / 'data/aof3-dwarves.zip') as archive:
        for stem in ['dwarvescampaign', 'dwarvescampaign-conversations']:
            path = ROOT / f'source/aof3-dwarves/{stem}-en.properties'
            assert path.read_bytes() == archive.read('com/aof/resource/text/i18n/' + path.name)
            hashes[path.name] = hashlib.sha256(path.read_bytes()).hexdigest()
            source[stem] = read(path, 'cp1252')
            zh[stem] = read(ROOT / f'translation/{stem}-zh.properties')
        root = ET.fromstring(archive.read('com/aof/resource/campaign/dwarvescampaign.xml'))
        nodes = {n.get('name'): n for n in root.findall('levels')}
        for field in ['title', 'description']:
            assert normalize(root.findtext(field)) == normalize(source['dwarvescampaign'][field])
        images, flags, excluded, counts = [], [], {}, {}
        commands, conditions, choices, tasks = {}, {}, {}, {}
        for name in LEVELS:
            node = nodes[name]
            values = extract(node, name, images, flags)
            keys = {k for k in source['dwarvescampaign'] if k.startswith(name + '.')}
            assert keys <= values.keys(), name
            excluded.update({k: v for k, v in values.items() if k not in keys})
            for key in keys:
                assert normalize(values[key]) == normalize(source['dwarvescampaign'][key]), key
                assert key in zh['dwarvescampaign'], key
                if key.endswith('.location.name'):
                    assert '(' + source['dwarvescampaign'][key] + ')' in zh['dwarvescampaign'][key]
            counts[name] = len(keys)
            for trigger in node.findall('triggers'):
                key = name + '.' + trigger.get('type')
                commands[key] = [{'command': c.text.strip(), 'condition': c.get('condition')}
                                 for c in trigger.findall('commands')]
                if trigger.get('condition'):
                    conditions[key] = trigger.get('condition')
                if trigger.get('type').startswith('on-select-'):
                    choices[key] = {**trigger.attrib, 'commands': commands[key]}
                if trigger.get('type').startswith('on-battle-task-'):
                    tasks[key] = {**trigger.attrib, 'commands': commands[key]}
        assert set(excluded) == INTERNAL
        assert sum(counts.values()) + 2 == 188
        assert len(source['dwarvescampaign']) - 2 == 981
        assert len(source['dwarvescampaign-conversations']) - 2 == 671
        dialogue_counts = {}
        for group in GROUPS:
            node = ET.fromstring(archive.read('com/aof/resource/conversation/' + group + '.xml'))
            assert not node.findall('.//commands') and not node.findall('.//trigger-ref')
            values = extract(node, group, images, flags)
            assert values.keys() == {k for k in source['dwarvescampaign-conversations'] if k.startswith(group + '.')}
            for key, value in values.items():
                assert normalize(value) == normalize(source['dwarvescampaign-conversations'][key]), key
                assert key in zh['dwarvescampaign-conversations'], key
            dialogue_counts[group] = len(values)
        assert sum(dialogue_counts.values()) == 60
        all_groups = {k.split('.')[0] for k in source['dwarvescampaign-conversations'] if '.' in k}
        boards = {}
        for name in LEVELS:
            board = nodes[name].findtext('board-file')
            if not board or board in boards:
                continue
            raw = archive.read('com/aof/resource/board/' + board)
            assert raw.startswith(b'BAT-ZIP-')
            data = zlib.decompress(raw[8:])
            assert data.startswith(bytes.fromhex('aced0005'))
            found = {g: data.count(b'\x74' + len(g).to_bytes(2, 'big') + g.encode('ascii')) for g in all_groups}
            boards[board] = {g: n for g, n in found.items() if n}
            assert set(boards[board]) <= set(GROUPS)
        available = {k.split('.conversations.')[0] for v in build['runtime_values'].values() for k in v if '.conversations.' in k}
        explicit, follow_ups, dynamic_exits = {}, {}, {}
        for key, values in commands.items():
            for value in values:
                cmd = value['command']
                for group in re.findall(r'(?:ConversationOn[A-Za-z]+,|play-conversation\s+)([A-Za-z0-9_]+)', cmd):
                    assert group in available, (key, group)
                    explicit.setdefault(group, []).append(key)
                for dest in re.findall(r'(?:goto|unlock-level)\s+(Level[A-Za-z0-9_]+)', cmd):
                    if dest not in LEVELS:
                        follow_ups.setdefault(dest, []).append(key)
                if cmd.startswith('goto ${'):
                    dynamic_exits.setdefault(key, []).append(cmd)
        assert set(GROUPS) <= set(explicit) | {g for b in boards.values() for g in b}

        def cmds(key):
            return [c['command'] for c in commands[key]]

        assert cmds('LevelSewers01.on-select-1')[-2:] == ['unlock-level LevelSewers02', 'goto-world-map']
        assert cmds('LevelSewers01.on-select-2')[-2:] == ['unlock-level LevelMageFin01', 'goto-world-map']
        assert 'give-gold 1200 true' in cmds('LevelSewers01.on-select-2')
        assert cmds('LevelSewers03.on-select-1') == ['goto LevelSewers04a']
        assert cmds('LevelSewers03.on-select-2') == ['goto LevelSewers04b']
        assert cmds('LevelSewers03.on-select-3') == ['give-unit-experience * 25', 'goto LevelSewers04c']
        assert cmds('LevelSewers04c.on-exit') == ['goto LevelSewers06']
        assert 'give-unit dwarflord Gilrock true' in cmds('LevelSewers06.on-exit')
        assert cmds('LevelSewers09.on-lose') == ['goto LevelDefeatNecromancerSewer']
        assert cmds('LevelSewers07.on-lose') == ['goto ${defeat-level-name}']
        assert cmds('LevelMageFin01.on-exit')[:2] == ['set-val tutorial', 'remove-unit-attribute * DisableCapture']
        assert 'give-unit mage Fin true' in cmds('LevelMageFin01.on-exit')
        assert cmds('LevelSewersExtra03.on-battle-task-1') == ['give-gold 500']
        assert 'LESS_EQUAL_7' in tasks['LevelSewersExtra03.on-battle-task-1']['condition']
        assert cmds('LevelSewersExtra03.on-battle-task-2') == ['give-items-direct PrayerBeadsItem']
        assert '第7回合结束前' in zh['dwarvescampaign']['LevelSewersExtra03.triggers.on-battle-task-1.text']
        unlock = [c.text.strip() for c in nodes['LevelTavern07'].findall('triggers/commands')]
        assert 'unlock-level LevelSewersExtra01' in unlock
        assert len(choices) == 5 and len(tasks) == 2 and len(boards) == 6
        report = {'source_sha256': hashes, 'content_entries': 248, 'source_content_entries': 1652,
                  'level_counts': counts, 'title_and_description_entries': 2, 'dialogue_counts': dialogue_counts,
                  'commands': commands, 'trigger_conditions': conditions, 'choices': choices, 'battle_tasks': tasks,
                  'excluded_internal_fields': excluded, 'source_only_keys_in_scope': [], 'images': images, 'flags': flags,
                  'board_dialogue_name_occurrences': boards, 'explicit_dialogue_references': explicit,
                  'untranslated_follow_up_destinations': follow_ups, 'dynamic_exits': dynamic_exits,
                  'side_quest_unlock': {'level': 'LevelTavern07', 'command': 'unlock-level LevelSewersExtra01'},
                  'limits': ['Entry counts do not establish word count or whole-game completion.',
                             'The brooch side quest is translated ahead of its later tavern unlock.',
                             'The generic defeat resource is included, but the dynamic defeat variable is not resolved by this XML audit.',
                             'Tutorial survival text and scripted defeat pages are retained; no runtime death behavior is inferred.',
                             'Serialized names do not establish runtime triggers or UI layout.'],
                  'installed': False, 'in_game_test': False}
    (ROOT / 'inspection/dwarves-batch1-xml-validation.json').write_bytes((json.dumps(report, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
    print(json.dumps({'entries': 248, 'source_entries': 1652, 'xml_nodes': len(LEVELS),
                      'content_groups': sum(v > 0 for v in counts.values()), 'dialogue_groups': len(GROUPS),
                      'choices': len(choices), 'tasks': len(tasks), 'boards': len(boards),
                      'board_name_occurrences': sum(sum(v.values()) for v in boards.values()),
                      'images': len(images), 'flags': len(flags), 'follow_ups': follow_ups}, ensure_ascii=False))


if __name__ == '__main__':
    main()
