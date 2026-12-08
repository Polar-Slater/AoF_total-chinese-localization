"""Audit Ratmen water-supply and restaurant missions and all directly linked dialogue."""
import argparse, contextlib, hashlib, io, json, re, runpy, zlib
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile
from check_human_complete import extract, normalize

ROOT = Path(__file__).resolve().parents[1]
LEVELS = [f'LevelSorodonRatmen{mission}01{part}' for mission in ['WaterSupply', 'RestaurantRaid'] for part in 'abcd']
GROUPS = '''R07_ElementalWater_damage R07_ElementalWater_death R08_DwarfDeathSeeker_damage
R08_DwarfDeathSeeker_death R08_DwarfWarrior_damage RXX_Indulf_damage RXX_Indulf_impatient
RXX_Indulf_story RXX_Lexa_damage RXX_RatmenBase_SewerDefense'''.split()
EXISTING_GROUPS = {'RXX_Indulf_damage', 'RXX_Lexa_damage'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game', type=Path, required=True)
    args = parser.parse_args()
    with contextlib.redirect_stdout(io.StringIO()):
        build = runpy.run_path(str(ROOT / 'build_translation.py'))
    read = build['read_properties']
    sources, zh, hashes = {}, {}, {}
    with ZipFile(args.game / 'data/aof5-ratmen.zip') as archive:
        for stem in ['ratmencampaign', 'ratmencampaign-conversations']:
            path = ROOT / f'source/aof5-ratmen/{stem}-en.properties'
            assert path.read_bytes() == archive.read('com/aof/resource/text/i18n/' + path.name)
            hashes[path.name] = hashlib.sha256(path.read_bytes()).hexdigest()
            sources[stem] = read(path, 'cp1252')
            zh[stem] = read(ROOT / f'translation/{stem}-zh.properties')
        root = ET.fromstring(archive.read('com/aof/resource/campaign/ratmencampaign.xml'))
        nodes = {n.get('name'): n for n in root.findall('levels')}
        images, flags, excluded, counts, dialogues, commands, triggers, boards = [], [], {}, {}, {}, {}, {}, {}
        all_groups = {k.split('.')[0] for k in sources['ratmencampaign-conversations'] if '.' in k}
        for name in LEVELS:
            node = nodes[name]
            values = extract(node, name, images, flags)
            keys = {k for k in sources['ratmencampaign'] if k.startswith(name + '.')}
            assert keys <= values.keys(), name
            excluded.update({k: v for k, v in values.items() if k not in keys})
            for key in keys:
                assert normalize(values[key]) == normalize(sources['ratmencampaign'][key]), key
                assert key in zh['ratmencampaign'], key
                if key.endswith('.location.name'):
                    assert '(' + sources['ratmencampaign'][key] + ')' in zh['ratmencampaign'][key]
            counts[name] = len(keys)
            for t in node.findall('triggers'):
                key = name + '.' + t.get('type')
                commands[key] = [dict(command=c.text.strip(), condition=c.get('condition')) for c in t.findall('commands')]
                triggers[key] = dict(t.attrib, commands=commands[key])
            board = node.findtext('board-file')
            if board:
                raw = archive.read('com/aof/resource/board/' + board)
                assert raw.startswith(b'BAT-ZIP-')
                data = zlib.decompress(raw[8:])
                assert data.startswith(bytes.fromhex('aced0005'))
                occurrences = {g: data.count(b'\x74' + len(g).to_bytes(2, 'big') + g.encode()) for g in all_groups}
                boards[board] = {g: n for g, n in occurrences.items() if n}
                assert set(boards[board]) <= set(GROUPS)
        assert sum(counts.values()) == 100 and len(excluded) == 2
        for key in excluded:
            assert key.endswith('.text') and nodes[key.split('.')[0]].get('type') == 'battle'
        for group in GROUPS:
            node = ET.fromstring(archive.read('com/aof/resource/conversation/' + group + '.xml'))
            values = extract(node, group, images, flags)
            assert values.keys() == {k for k in sources['ratmencampaign-conversations'] if k.startswith(group + '.')}
            for key, value in values.items():
                assert normalize(value) == normalize(sources['ratmencampaign-conversations'][key]), key
                assert key in zh['ratmencampaign-conversations']
            dialogues[group] = len(values)
            assert not node.findall('.//commands') and not node.findall('.//trigger-ref')
        assert sum(dialogues.values()) == 68
        assert sum(n for g, n in dialogues.items() if g not in EXISTING_GROUPS) == 52
        assert not images and not flags
        refs, follow, dynamic = {}, {}, {}
        for key, items in commands.items():
            for item in items:
                c = item['command']
                for group in re.findall(r'(?:ConversationOn[A-Za-z]+,|play-conversation\s+)([A-Za-z0-9_]+)', c):
                    assert group in GROUPS, (key, group)
                    refs.setdefault(group, []).append(key)
                for dest in re.findall(r'(?:goto|unlock-level)\s+(Level[A-Za-z0-9_]+)', c):
                    assert dest in nodes, dest
                    if dest not in LEVELS:
                        follow.setdefault(dest, []).append(key)
                if c.startswith('goto ${'):
                    dynamic.setdefault(key, []).append(c)
        assert set(GROUPS) == set(refs) | {g for b in boards.values() for g in b}
        def cmds(key):
            return [c['command'] for c in commands[key]]
        for mission, turn in [('WaterSupply', 16), ('RestaurantRaid', 12)]:
            prefix = 'LevelSorodonRatmen' + mission + '01'
            assert cmds(prefix + 'a.on-exit') == ['lock-level *', 'goto ' + prefix + 'b']
            assert cmds(prefix + 'b.on-exit') == ['goto ' + prefix + 'c']
            assert cmds(prefix + 'c.on-init') == ['give-unit-attribute Indulf ConversationOnDamage,RXX_Indulf_damage,3',
                'give-unit-attribute Lexa ConversationOnDamage,RXX_Lexa_damage',
                f'give-unit-attribute Indulf ConversationOnTurn,RXX_Indulf_impatient,{turn}']
            assert cmds(prefix + 'c.on-win') == ['goto ' + prefix + 'd']
            assert cmds(prefix + 'c.on-lose') == ['goto ${defeat-level-name}']
        water = 'LevelSorodonRatmenWaterSupply01'
        restaurant = 'LevelSorodonRatmenRestaurantRaid01'
        assert cmds(water + 'd.on-exit') == ['lock-level LevelRatmenPlayerBase01', 'lock-level LevelRatmenPlayerBase02',
            'lock-level LevelRatmenPlayerBase03', 'unlock-level LevelSorodonRatmenSewerDefense01a',
            'play-conversation RXX_RatmenBase_SewerDefense', 'goto-world-map']
        assert cmds(restaurant + 'd.on-exit') == ['unlock-level LevelSorodonRatmenDairyRaid01a', 'give-gold 500',
            'play-conversation RXX_Indulf_story', 'goto-world-map']
        tasks = {k: v for k, v in triggers.items() if '.on-battle-task-' in k}
        expected = [(water + 'c.on-battle-task-2', 'elementalfire', 8, 'DiamondItem', '钻石'),
                    (restaurant + 'c.on-battle-task-1', 'dwarfwarrior', 6, 'ImprovedLifePotionItem', '生命精华'),
                    (restaurant + 'c.on-battle-task-2', 'dwarfflamethrower', 4, 'RingOfProtectionItem', '防护戒指')]
        for key, unit, turn, item, label in expected:
            assert tasks[key]['condition'] == f"(${{battle-enemy-type-{unit}-count}}=='0')AND(${{battle-turn-number}}LESS_EQUAL_{turn})"
            assert cmds(key) == ['give-items-direct ' + item]
            translated = zh['ratmencampaign'][key.replace('.on-battle', '.triggers.on-battle') + '.text']
            assert translated.startswith(label + '：') and f'第{turn}回合结束前' in translated
        key = water + 'c.on-battle-task-1'
        assert tasks[key]['condition'] == "(${battle-over}=='true')AND(${battle-ally-dead-count}=='0')"
        assert cmds(key) == ['give-gold 500'] and len(tasks) == 4
        assert not any('.on-select-' in k for k in triggers)
        scope = build['campaign_coverage']['ratmencampaign']
        assert set(LEVELS) <= set(scope['levels']) and set(GROUPS) <= set(scope['conversation_families'])
        assert scope['separate_expansion_resources'] == ['quickfemaleassassindlc', 'machinewardlc']
        assert len(zh['ratmencampaign']) - 2 == 765 and len(zh['ratmencampaign-conversations']) - 2 == 385
        # Cross-check base locks and follow-up entry existence without counting those missions as translated.
        base = ET.fromstring(archive.read('com/aof/resource/campaign/level/shared/ratmen-base.xml'))
        base_nodes = {n.get('name') for n in base.findall('levels')}
        assert {f'LevelRatmenPlayerBase0{i}' for i in range(1, 4)} <= base_nodes
        assert set(follow) == {'LevelSorodonRatmenSewerDefense01a', 'LevelSorodonRatmenDairyRaid01a'}
        assert sum(sum(b.values()) for b in boards.values()) == 5
        report = dict(source_sha256=hashes, level_counts=counts, dialogue_counts=dialogues,
            existing_dialogue_groups_rechecked=sorted(EXISTING_GROUPS), commands=commands, triggers=triggers,
            battle_tasks=tasks, excluded_internal_fields=excluded, images=images, flags=flags,
            board_dialogue_name_occurrences=boards, explicit_dialogue_references=refs,
            follow_up_destinations_outside_batch=follow, dynamic_failure_exits=dynamic,
            new_content_entries=152, translated_main_campaign_entries=1150, source_main_campaign_entries=3710,
            separate_expansion_level_entries=616, installed=False, in_game_test=False,
            limits=['Base defense and dairy raid are unlocked follow-ups, not translated in this batch.',
                    'Water mission has a conditional 500-gold task, not an unconditional result-page payment.',
                    'Static conditions and serialized dialogue names do not establish runtime triggers, rewards or layout.'])
        (ROOT / 'inspection/ratmen-batch3-xml-validation.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print(json.dumps(dict(new_entries=152, nodes=8, new_dialogue_groups=8, dialogue_groups_checked=10,
            tasks=4, inclusive_deadlines=3, boards=2, serialized_names=5, status='PASS')))


if __name__ == '__main__':
    main()
