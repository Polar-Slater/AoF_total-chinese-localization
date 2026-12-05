"""Audit the Iron Killer opening through the return to church and base unlock."""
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
LEVELS = '''LevelCoastVillage01 LevelCoastVillage02 LevelCoastVillage03 LevelCoastVillage04
LevelHighPriest01 LevelHighPriest02 LevelVampireCrypt01 LevelVampireCrypt02
LevelVampireCrypt03 LevelVampireCrypt03b LevelVampireCrypt04 LevelVampireCrypt05
LevelWolfAmbush01 LevelWolfAmbush02 LevelWolfAmbush03 LevelHolyChurch01
LevelHolyChurch01b LevelHolyChurch02 LevelDefeat'''.split()
GROUPS = '''V01_Bowman_activation V01_Footman_damage V01_Footman_death V01_Peasant_death
V02_RoyalGuard_damage V02_Skeleton_death V02_Zombie_death V03_Vampire_damage
V03_Zombie_damage V03_Zombie_death V04_Wolf_damage V04_Wolf_death
VXX_Angela_damage VXX_Angela_impatient VXX_Franky_damage VXX_Nazell_damage
VXX_Nazell_info VXX_SeaPeopleBase_unlocked'''.split()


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
        for field in ['title', 'description']:
            assert normalize(root.findtext(field)) == normalize(sources['vampirehuntercampaign'][field])
        counts, dialogue_counts, commands, choices, tasks, boards = {}, {}, {}, {}, {}, {}
        images, flags = [], []
        for name in LEVELS:
            node = nodes[name]
            values = extract(node, name, images, flags)
            expected = {k for k in sources['vampirehuntercampaign'] if k.startswith(name + '.')}
            assert values.keys() == expected, name
            for k, value in values.items():
                assert normalize(value) == normalize(sources['vampirehuntercampaign'][k]), k
                assert k in zh['vampirehuntercampaign'], k
                if k.endswith('.location.name'):
                    assert '(' + sources['vampirehuntercampaign'][k] + ')' in zh['vampirehuntercampaign'][k], k
            counts[name] = len(values)
            for trigger in node.findall('triggers'):
                key = name + '.' + trigger.get('type')
                commands[key] = [{'command': c.text.strip(), 'condition': c.get('condition')} for c in trigger.findall('commands')]
                if trigger.get('type').startswith('on-select-'):
                    choices[key] = {**trigger.attrib, 'commands': commands[key]}
                if trigger.get('type').startswith('on-battle-task-'):
                    tasks[key] = {**trigger.attrib, 'commands': commands[key]}
            filename = node.findtext('board-file')
            if filename:
                raw = archive.read('com/aof/resource/board/' + filename)
                assert raw.startswith(b'BAT-ZIP-')
                data = zlib.decompress(raw[8:])
                assert data.startswith(bytes.fromhex('aced0005'))
                all_groups = {k.split('.')[0] for k in sources['vampirehuntercampaign-conversations'] if '.' in k}
                found = {g: data.count(b'\x74' + len(g).to_bytes(2, 'big') + g.encode('ascii')) for g in all_groups}
                boards[filename] = {g: n for g, n in found.items() if n}
                assert set(boards[filename]) <= set(GROUPS)
        for group in GROUPS:
            node = ET.fromstring(archive.read('com/aof/resource/conversation/' + group + '.xml'))
            assert not node.findall('.//trigger-ref') and not node.findall('.//commands')
            values = extract(node, group, images, flags)
            assert values.keys() == {k for k in sources['vampirehuntercampaign-conversations'] if k.startswith(group + '.')}
            for k, value in values.items():
                assert normalize(value) == normalize(sources['vampirehuntercampaign-conversations'][k]), k
                assert k in zh['vampirehuntercampaign-conversations'], k
            dialogue_counts[group] = len(values)
        assert sum(counts.values()) + 2 == 314
        assert sum(dialogue_counts.values()) == 92
        available = {k.split('.conversations.')[0] for v in build['runtime_values'].values() for k in v if '.conversations.' in k}
        refs, follow_ups, dynamic_exits = {}, {}, {}
        for key, cmd in commands.items():
            for c in cmd:
                for group in re.findall(r'(?:ConversationOn[A-Za-z]+,|play-conversation\s+)([A-Za-z0-9_]+)', c['command']):
                    assert group in available, (key, group)
                    refs.setdefault(group, []).append(key)
                for dest in re.findall(r'(?:goto|unlock-level)\s+(Level[A-Za-z0-9_]+)', c['command']):
                    if dest not in LEVELS:
                        follow_ups.setdefault(dest, []).append(key)
                if c['command'].startswith('goto ${'):
                    dynamic_exits.setdefault(key, []).append(c['command'])
        assert set(GROUPS) <= set(refs) | {g for b in boards.values() for g in b}
        def cmds(key):
            return [c['command'] for c in commands[key]]
        assert cmds('LevelCoastVillage02.on-select-2')[-1] == 'goto LevelVampireCrypt05'
        assert 'give-gold 1220 true' in cmds('LevelCoastVillage02.on-select-2')
        assert cmds('LevelCoastVillage03.on-win')[-1] == cmds('LevelCoastVillage03.on-lose')[-1] == 'goto LevelCoastVillage04'
        assert 'give-gold 731' in cmds('LevelHighPriest01.on-exit')
        assert cmds('LevelVampireCrypt03b.on-exit') == [
            'remove-items QualityPistolItem 999', 'give-unit-attribute Angela SilverPistolItem true',
            'give-item QualityPistolItem 1 true', 'goto LevelVampireCrypt04']
        assert 'give-unit mageelementalist Nazell' in cmds('LevelVampireCrypt05.on-exit')
        assert 'play-conversation VXX_Nazell_info' in cmds('LevelVampireCrypt05.on-exit')
        assert cmds('LevelHolyChurch02.on-exit')[:3] == [
            'set-val tutorial', 'remove-unit-attribute * DisableCapture', 'remove-units-but-heroes * false']
        assert cmds('LevelHolyChurch02.on-exit')[-3:] == [
            'unlock-level LevelSeaPeoplePlayerBase01', 'play-conversation VXX_SeaPeopleBase_unlocked', 'goto-world-map']
        for index, turn in [(1, 8), (2, 6)]:
            key = f'LevelWolfAmbush02.on-battle-task-{index}'
            assert f'LESS_EQUAL_{turn}' in tasks[key]['condition']
            assert f'第{turn}回合结束前' in zh['vampirehuntercampaign'][key.replace('.on-', '.triggers.on-') + '.text']
        assert cmds('LevelWolfAmbush02.on-battle-task-1') == ['give-items-direct LifePotionItem LifePotionItem']
        assert cmds('LevelWolfAmbush02.on-battle-task-2') == ['give-item SwampMaceItem']
        assert len(choices) == 5 and len(tasks) == 2 and len(boards) == 4
        base = ET.fromstring(archive.read('com/aof/resource/campaign/level/shared/seapeople-base.xml'))
        base_node = next(n for n in base.findall('levels') if n.get('name') == 'LevelSeaPeoplePlayerBase01')
        shared = read(ROOT / 'source/aof-data/shared-en.properties', 'cp1252')
        runtime_keys = {k for v in build['runtime_values'].values() for k in v}
        base_fields = extract(base_node, 'LevelSeaPeoplePlayerBase01', [], [])
        for k, v in base_fields.items():
            assert normalize(v) == normalize(shared[k]) and k in runtime_keys, k
        report = {'source_sha256': hashes, 'translated_content_entries': 406,
                  'main_campaign_source_content_entries': 3972, 'raw_level_source_entries': 2847,
                  'separately_counted_expansion_level_entries': 650, 'main_level_source_entries': 2197,
                  'dialogue_source_entries': 1775, 'new_content_entries': 388,
                  'level_counts': counts, 'dialogue_counts': dialogue_counts,
                  'commands': commands, 'choices': choices, 'battle_tasks': tasks,
                  'board_dialogue_name_occurrences': boards, 'explicit_dialogue_references': refs,
                  'follow_up_destinations_outside_batch': follow_ups, 'dynamic_exits': dynamic_exits,
                  'shared_base_fields_checked': len(base_fields), 'images': images, 'flags': flags,
                  'excluded_internal_fields': [], 'source_only_keys_in_scope': [],
                  'limits': ['Main campaign totals exclude 650 entries already counted under two expansions.',
                             'Static commands do not establish runtime effects, dynamic defeat values or layout.',
                             'The coast assault has the same story exit on victory and defeat; prose is preserved.'],
                  'installed': False, 'in_game_test': False}
    (ROOT / 'inspection/vampirehunter-batch1-xml-validation.json').write_bytes((json.dumps(report, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
    print(json.dumps({'entries': 406, 'new_entries': 388, 'xml_nodes': len(LEVELS), 'groups': len(GROUPS),
                      'boards': len(boards), 'board_names': sum(sum(v.values()) for v in boards.values()),
                      'images': len(images), 'flags': len(flags), 'base_fields': len(base_fields),
                      'follow_ups': follow_ups}, ensure_ascii=False))


if __name__ == '__main__':
    main()
