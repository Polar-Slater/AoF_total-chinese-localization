"""Audit Ratmen sewer-defense and dairy-raid missions and all directly linked dialogue."""
import argparse, contextlib, hashlib, io, json, re, runpy, zlib
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile
from check_human_complete import extract, normalize

ROOT = Path(__file__).resolve().parents[1]
LEVELS = [f'LevelSorodonRatmen{mission}01{part}' for mission in ['DairyRaid', 'SewerDefense'] for part in 'abcd']
GROUPS = """R10_Bull_activation R10_TreasureChest_damage R11_DwarvenLord_death
RXX_Indulf_damage RXX_Indulf_impatient RXX_Indulf_story RXX_Lexa_damage""".split()
EXISTING_GROUPS = {'RXX_Indulf_damage', 'RXX_Indulf_impatient', 'RXX_Indulf_story', 'RXX_Lexa_damage'}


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
        assert sum(counts.values()) == 126 and len(excluded) == 2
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
        assert sum(dialogues.values()) == 52
        assert sum(n for g, n in dialogues.items() if g not in EXISTING_GROUPS) == 12
        assert images == ['LevelSorodonRatmenDairyRaid01c.conversations.0'] and not flags
        refs, follow, dynamic = {}, {}, {}
        for key, items in commands.items():
            for item in items:
                c = item['command']
                for group in re.findall(r'(?:ConversationOn[A-Za-z]+,|play-conversation\s+)([A-Za-z0-9_]+)', c):
                    assert group in GROUPS, (key, group)
                    refs.setdefault(group, []).append(key)
                for dest in re.findall(r'(?:goto|unlock-level)\s+(Level[A-Za-z0-9_]+)', c):
                    assert dest in nodes or dest in {'LevelRatmenPlayerBase01', 'LevelRatmenPlayerBase02', 'LevelRatmenPlayerBase03'}, dest
                    if dest not in LEVELS:
                        follow.setdefault(dest, []).append(key)
                if c.startswith('goto ${'):
                    dynamic.setdefault(key, []).append(c)
        assert set(GROUPS) == set(refs) | {g for b in boards.values() for g in b}
        def cmds(key):
            return [c['command'] for c in commands[key]]
        dairy = 'LevelSorodonRatmenDairyRaid01'
        defense = 'LevelSorodonRatmenSewerDefense01'
        for prefix, turn in [(dairy, 20), (defense, 16)]:
            assert cmds(prefix + 'a.on-exit') == ['lock-level *', 'goto ' + prefix + 'b']
            assert cmds(prefix + 'c.on-init') == ['give-unit-attribute Indulf ConversationOnDamage,RXX_Indulf_damage,3',
                'give-unit-attribute Lexa ConversationOnDamage,RXX_Lexa_damage',
                f'give-unit-attribute Indulf ConversationOnTurn,RXX_Indulf_impatient,{turn}']
            assert cmds(prefix + 'c.on-lose') == ['goto ${defeat-level-name}']
        assert cmds(dairy + 'b.on-exit') == ['clear-units-cache A', 'add-units-cache A * true',
            'remove-units-but-heroes * false', 'goto ' + dairy + 'c']
        assert cmds(dairy + 'c.on-win') == ['retrieve-units-cache A', 'clear-units-cache A', 'goto ' + dairy + 'd']
        assert cmds(dairy + 'd.on-exit') == ['give-gold 500', 'play-conversation RXX_Indulf_story', 'goto-world-map']
        assert cmds(defense + 'b.on-exit') == ['goto ' + defense + 'c']
        assert cmds(defense + 'c.on-win') == ['goto ' + defense + 'd']
        assert commands[defense + 'd.on-exit'] == [
            dict(command=f'unlock-level LevelRatmenPlayerBase0{i}', condition="(${player-base-level}=='" + str(i) + "')") for i in range(1, 4)
        ] + [dict(command='give-gold 1000', condition=None), dict(command='goto-world-map', condition=None)]
        tasks = {k: v for k, v in triggers.items() if '.on-battle-task-' in k}
        key = dairy + 'c.on-battle-task-1'
        assert tasks[key]['condition'] == '(${battle-team-Cheese-unit-count}==0)'
        assert tasks[key]['task-mandatory'] == 'true'
        assert cmds(key) == ['set-val battle-team-Cheese-unit-count', 'give-items-direct CheeseItem CheeseItem CheeseItem']
        key = defense + 'c.on-battle-task-1'
        assert tasks[key]['condition'] == "(${battle-enemy-hero-count}=='0')AND(${battle-turn-number}LESS_EQUAL_8)"
        assert cmds(key) == ['give-items-direct RingOfMagicItem']
        assert zh['ratmencampaign'][defense + 'c.triggers.on-battle-task-1.text'] == '魔法戒指：在第8回合结束前消灭加达尔'
        key = defense + 'c.on-battle-task-2'
        assert tasks[key]['condition'] == "(${battle-enemy-type-dwarfgunner-count}=='0')AND(${battle-turn-number}LESS_EQUAL_6)"
        assert cmds(key) == ['give-items-direct SpeedPotionItem SpeedPotionItem']
        assert zh['ratmencampaign'][defense + 'c.triggers.on-battle-task-2.text'] == '2瓶迅捷灵药：在第6回合结束前消灭所有火枪手'
        assert len(tasks) == 3 and not any('.on-select-' in k for k in triggers)
        scope = build['campaign_coverage']['ratmencampaign']
        assert set(LEVELS) <= set(scope['levels']) and set(GROUPS) <= set(scope['conversation_families'])
        assert scope['separate_expansion_resources'] == ['quickfemaleassassindlc', 'machinewardlc']
        assert len(zh['ratmencampaign']) - 2 == 891 and len(zh['ratmencampaign-conversations']) - 2 == 397
        base = ET.fromstring(archive.read('com/aof/resource/campaign/level/shared/ratmen-base.xml'))
        base_nodes = {n.get('name') for n in base.findall('levels')}
        assert set(follow) == {f'LevelRatmenPlayerBase0{i}' for i in range(1, 4)} <= base_nodes
        assert sum(sum(b.values()) for b in boards.values()) == 7
        # Verify the two already translated predecessor missions unlock these exact entries.
        unlocks = {}
        for predecessor, target in [('LevelSorodonRatmenWaterSupply01d', defense + 'a'),
                                    ('LevelSorodonRatmenRestaurantRaid01d', dairy + 'a')]:
            items = [c.text.strip() for c in nodes[predecessor].findall('triggers/commands')]
            assert 'unlock-level ' + target in items
            unlocks[predecessor] = target
        report = dict(source_sha256=hashes, level_counts=counts, dialogue_counts=dialogues,
            existing_dialogue_groups_rechecked=sorted(EXISTING_GROUPS), commands=commands, triggers=triggers,
            battle_tasks=tasks, excluded_internal_fields=excluded, images=images, flags=flags,
            board_dialogue_name_occurrences=boards, explicit_dialogue_references=refs,
            shared_base_destinations=follow, dynamic_failure_exits=dynamic, predecessor_unlocks=unlocks,
            new_content_entries=138, translated_main_campaign_entries=1288, source_main_campaign_entries=3710,
            separate_expansion_level_entries=616, installed=False, in_game_test=False,
            limits=['Mandatory cheese task checks the Cheese team count, not a hardcoded chest quantity.',
                    'Gaddar task checks all remaining enemy heroes; no runtime kill/reward behavior established.',
                    'Base reopening depends on player-base-level; this does not prove other state values or layout.',
                    'Original story wording and scene order are preserved; static validation is not in-game testing.'])
        (ROOT / 'inspection/ratmen-batch4-xml-validation.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print(json.dumps(dict(new_entries=138, nodes=8, new_dialogue_groups=3, dialogue_groups_checked=7,
            tasks=3, inclusive_deadlines=2, boards=2, serialized_names=7, status='PASS')))


if __name__ == '__main__':
    main()
