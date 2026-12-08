"""Audit Sorodon city, sewer maze, first Ratmen encounter and their dialogue dependencies."""
import argparse, contextlib, hashlib, io, json, re, runpy
import xml.etree.ElementTree as ET
import zlib
from pathlib import Path
from zipfile import ZipFile
from check_human_complete import extract, normalize

ROOT = Path(__file__).resolve().parents[1]
GROUPS = '''R03_Footman_damage R03_Footman_death R04_Necromancer_activation
R04_Orc_activation R04_RoyalGuard_activation R05_Cyclops_damage R05_Cyclops_death
R05_DwarfWarrior_activation R05_Mage_activation R06_Lexa_turn R06_RatGuardian_damage
RXX_Indulf_damage RXX_Lexa_damage RXX_RatmenBase_unlocked RXX_SorodonBazaar_intro
RXX_SorodonSewersBattle_select RXX_SorodonSewers_intro RXX_SorodonTavernDrunkardEntry
RXX_SorodonTavernRound1 RXX_SorodonTavernRound3 RXX_SorodonTavernRound5
RXX_SorodonTavernRound8 RXX_SorodonTavernRoundAny RXX_SorodonTavernRumours'''.split()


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
        ordered = list(nodes)
        levels = ordered[ordered.index('LevelSorodon01'):ordered.index('LevelSorodonRatmenWaterSupply01a')]
        assert len(levels) == 38
        images, flags, excluded, counts, dialogues, commands, triggers, boards = [], [], {}, {}, {}, {}, {}, {}
        all_groups = {k.split('.')[0] for k in sources['ratmencampaign-conversations'] if '.' in k}
        for name in levels:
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
        assert sum(counts.values()) == 424
        assert {k for k, v in counts.items() if not v} == {'LevelSorodonBazaar01', 'LevelSorodonTavernShop01'}
        assert len(excluded) == 4
        for key in excluded:
            assert key.endswith('.text') and nodes[key.split('.')[0]].get('type') == 'battle'
        selection_refs = []
        for group in GROUPS:
            node = ET.fromstring(archive.read('com/aof/resource/conversation/' + group + '.xml'))
            values = extract(node, group, images, flags)
            assert values.keys() == {k for k in sources['ratmencampaign-conversations'] if k.startswith(group + '.')}
            for key, value in values.items():
                assert normalize(value) == normalize(sources['ratmencampaign-conversations'][key]), key
                assert key in zh['ratmencampaign-conversations']
            dialogues[group] = len(values)
            assert not node.findall('.//commands')
            for ref in node.findall('.//trigger-ref'):
                target = ref.get('level') + '.' + ref.get('type')
                assert target in triggers, target
                selection_refs.append(dict(group=group, target=target))
        assert sum(dialogues.values()) == 269 and len(selection_refs) == 4
        available = {k.split('.conversations.')[0] for v in build['runtime_values'].values() for k in v if '.conversations.' in k}
        refs, follow, dynamic = {}, {}, {}
        for key, items in commands.items():
            for item in items:
                c = item['command']
                for group in re.findall(r'(?:ConversationOn[A-Za-z]+,|play-conversation\s+)([A-Za-z0-9_]+)', c):
                    assert group in available, (key, group)
                    refs.setdefault(group, []).append(key)
                for dest in re.findall(r'(?:goto|unlock-level)\s+(Level[A-Za-z0-9_]+)', c):
                    if dest not in levels:
                        follow.setdefault(dest, []).append(key)
                if '${return-level-name}' in c:
                    dynamic.setdefault(key, []).append(c)
        assert set(GROUPS) == ({g for g in refs if g.startswith('R')} | {g for b in boards.values() for g in b})
        def cmds(key):
            return [c['command'] for c in commands[key]]
        for name, target in [('LevelSorodon01a', 'LevelSorodon02'), ('LevelSorodonTavernBrawl01b', 'LevelSorodonTavernBrawl01c')]:
            assert cmds(name + '.on-win') == cmds(name + '.on-lose') == ['goto ' + target]
        for name in ['LevelSorodonTownHall01b', 'LevelSorodonTavernBrawl01a']:
            assert cmds(name + '.on-exit')[:3] == ['clear-units-cache A', 'add-units-cache A * true', 'remove-units-but-heroes * false']
        for result in ['on-win', 'on-lose']:
            assert cmds('LevelSorodonTownHall01c.' + result)[-3:] == ['retrieve-units-cache A', 'clear-units-cache A', 'goto LevelSorodon02']
        rewards = cmds('LevelSorodonTavernBrawl01c.on-exit')
        assert rewards == ['give-items-direct LifePotionItem LifePotionItem ImprovedLifePotionItem', 'give-unit-experience * 100',
                           'retrieve-units-cache A', 'clear-units-cache A', 'set-val ratmencampaign-sorodon-tavern-trade yes', 'goto LevelSorodonTavern01a']
        tavern = 'LevelSorodonTavern01a'
        assert cmds(tavern + '.on-select-5') == ['play-conversation RXX_SorodonTavernRumours true', 'set-val ratmencampaign-sewers-unlocked yes', 'goto *']
        rounds = commands[tavern + '.on-select-6']
        assert rounds[0]['command'] == 'give-gold -100'
        assert triggers[tavern + '.on-select-6']['condition'] == '${gold}GREATER_EQUAL_100'
        assert [c for c in rounds if c['command'].startswith('give-items')] == [dict(command='give-items-direct AntidotePotionItem AntidotePotionItem AntidotePotionItem', condition="(${ratmen-campaign-sorodon-tavern-rounds-counter}=='3')")]
        for i, group in [(1, '1'), (3, '3'), (5, '5'), (8, '8')]:
            assert dict(command=f'play-conversation RXX_SorodonTavernRound{group} true', condition=f"(${{ratmen-campaign-sorodon-tavern-rounds-counter}}=='{i}')") in rounds
        for i, game in [(7, 'Cards'), (8, 'Dice')]:
            assert cmds(f'{tavern}.on-select-{i}') == ['set-val return-level-name ${level-name}', f'play-conversation SXX_Game{game}_init_select true']
        tasks = {k: v for k, v in triggers.items() if '.on-battle-task-' in k}
        for key, turn, item in [('LevelSorodonTownHall01c.on-battle-task-1', 4, 'HeroismPotionItem'),
                                ('LevelSorodonTavernBrawl01b.on-battle-task-1', 6, 'BeltOfStrengthItem'),
                                ('LevelSorodonTavernBrawl01b.on-battle-task-2', 8, 'GoldBarItem')]:
            assert f'LESS_EQUAL_{turn}' in tasks[key]['condition']
            assert cmds(key) == ['give-items-direct ' + item]
            assert f'第{turn}回合结束前' in zh['ratmencampaign'][key.replace('.on-battle', '.triggers.on-battle') + '.text']
        assert len(tasks) == 3
        encounter = 'LevelSorodonSewersBattle'
        for i, item in [(2, 'AntidotePotionItem'), (3, 'AdvancedAntidotePotionItem')]:
            key = f'{encounter}.on-select-{i}'
            assert cmds(key) == ['set-val ratmencampaign-sorodon-sewers-slimes-battle-counter 2', f'remove-items {item} 1', 'noop-final']
            assert triggers[key]['condition'] == "(${item-" + item + "-count}!='0')"
        maze = [n for n in levels if n.startswith('LevelSorodonSewers') and nodes[n].get('type') == 'select' and n != 'LevelSorodonSewers01']
        assert len(maze) == 19
        for name in maze:
            c = cmds(name + '.on-init')
            var = 'ratmencampaign-sorodon-sewers-return-level-name' if name == 'LevelSorodonSewers02' else 'return-level-name'
            assert c[0] == 'set-val ' + var + ' ${level-name}'
            assert c[1].endswith('(parseInt(${ratmencampaign-sorodon-sewers-slimes-battle-counter})||0)+1+(${random}%3)')
            assert c[2] == 'play-conversation RXX_SorodonSewersBattle_select true'
            assert commands[name + '.on-init'][2]['condition'] == '${ratmencampaign-sorodon-sewers-slimes-battle-counter}GREATER_EQUAL_10'
        assert cmds('LevelSorodonSewers06e.on-select-2') == ['goto LevelSorodonRatmen01a']
        rats = 'LevelSorodonSewersRatmen01b'
        assert cmds(rats + '.on-init') == ['give-unit-attribute Indulf ConversationOnDamage,RXX_Indulf_damage,3',
            'give-unit-attribute Lexa ConversationOnDamage,RXX_Lexa_damage', 'give-unit-attribute Indulf ConversationOnTurn,R06_Lexa_turn,4']
        assert cmds(rats + '.on-win') == cmds(rats + '.on-lose') == ['remove-units-but-heroes * false', 'retrieve-units-cache A',
            'clear-units-cache A', 'give-unit-experience * 250', 'goto LevelSorodonSewersRatmen01c']
        assert cmds('LevelSorodonSewersRatmen02.on-exit') == ['change-gui-style ratmen', 'goto LevelSorodonSewersRatmen03']
        # Shared base is already localized. Verify its entry rather than duplicate its keys.
        base = ET.fromstring(archive.read('com/aof/resource/campaign/level/shared/ratmen-base.xml'))
        base_nodes = {n.get('name'): n for n in base.findall('levels')}
        assert 'LevelRatmenPlayerBase01' in base_nodes
        base_values = extract(base_nodes['LevelRatmenPlayerBase01'], 'LevelRatmenPlayerBase01', [], [])
        shared_en = read(ROOT / 'source/aof-data/shared-en.properties', 'cp1252')
        shared_zh = build['runtime_values']['shared-zh.properties']
        for key, value in base_values.items():
            assert normalize(value) == normalize(shared_en[key]) and key in shared_zh, key
        for dest in follow:
            assert dest in nodes or dest in base_nodes, dest
        scope = build['campaign_coverage']['ratmencampaign']
        assert {n for n in levels if counts[n]} <= set(scope['levels'])
        assert set(GROUPS) <= set(scope['conversation_families'])
        assert scope['separate_expansion_resources'] == ['quickfemaleassassindlc', 'machinewardlc']
        assert len(zh['ratmencampaign']) - 2 == 665 and len(zh['ratmencampaign-conversations']) - 2 == 333
        report = dict(source_sha256=hashes, level_counts=counts, dialogue_counts=dialogues, commands=commands,
            triggers=triggers, choices={k: v for k, v in triggers.items() if '.on-select-' in k}, battle_tasks=tasks,
            excluded_internal_fields=excluded, images=images, flags=flags, board_dialogue_name_occurrences=boards,
            explicit_dialogue_references=refs, dialogue_selection_references=selection_refs, follow_up_destinations=follow,
            dynamic_battle_returns=dynamic, shared_base_entry_fields_checked=list(base_values),
            new_content_entries=693, translated_main_campaign_entries=998, source_main_campaign_entries=3710,
            separate_expansion_level_entries=616, installed=False, in_game_test=False,
            limits=['REP-019: first sewer junction writes a different return variable from the random-battle consumer; runtime untested.',
                    'Battle-over reward condition does not explicitly check the winning team; actual task evaluation untested.',
                    'Static command and board checks do not establish runtime behavior, discounts or layout.',
                    'Post-alliance missions remain outside this batch; shared base and minigames keep separate coverage.'])
        (ROOT / 'inspection/ratmen-batch2-xml-validation.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print(json.dumps(dict(new_entries=693, nodes=len(levels), dialogue_groups=len(dialogues),
            choices=len(report['choices']), tasks=len(tasks), boards=len(boards),
            serialized_names=sum(sum(b.values()) for b in boards.values()), images=images, flags=flags,
            shared_base_fields=len(base_values), status='PASS'), ensure_ascii=False))


if __name__ == '__main__':
    main()
