"""Audit complete Ratmen text against installed archives, XML and dialogue references."""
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
from expansion_levels import level_values, quick_internal_fields, machine_internal_fields

ROOT = Path(__file__).resolve().parents[1]
STEM = 'ratmencampaign'
EXPANSIONS = {'LevelQuickFemaleAssassin': ('quickfemaleassassindlc', 293, quick_internal_fields),
              'LevelMachineWar': ('machinewardlc', 323, machine_internal_fields)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game', type=Path, required=True)
    args = parser.parse_args()
    with contextlib.redirect_stdout(io.StringIO()):
        build = runpy.run_path(str(ROOT / 'build_translation.py'))
    read = build['read_properties']
    scope = build['campaign_coverage'][STEM]
    groups = scope['conversation_families']
    assert len(groups) == 155
    assert scope['separate_expansion_resources'] == [v[0] for v in EXPANSIONS.values()]
    sources, zh, hashes = {}, {}, {}
    runtime = {k for values in build['runtime_values'].values() for k in values}
    available = {k.split('.conversations.')[0] for k in runtime if '.conversations.' in k}
    with ZipFile(args.game / 'data/aof5-ratmen.zip') as archive:
        for stem in [STEM, STEM + '-conversations']:
            p = ROOT / f'source/aof5-ratmen/{stem}-en.properties'
            assert p.read_bytes() == archive.read('com/aof/resource/text/i18n/' + p.name)
            hashes[p.name] = hashlib.sha256(p.read_bytes()).hexdigest()
            sources[stem] = read(p, 'cp1252')
            zh[stem] = read(ROOT / f'translation/{stem}-zh.properties')
        expansion_checks = {}
        for prefix, (expansion, count, internal) in EXPANSIONS.items():
            keys = {k for k in sources[STEM] if k.startswith(prefix)}
            assert len(keys) == count and not keys & zh[STEM].keys()
            assert read(ROOT / f'translation/{expansion}-zh.properties').keys() - {'CAMPAIGN', 'LOCALE'} == keys
            with ZipFile(args.game / f'data/aof5-{expansion.removesuffix("dlc")}-dlc.zip') as a:
                xml = a.read(f'com/aof/resource/campaign/level/{STEM}/{expansion}.xml')
            selected = {k: sources[STEM][k] for k in keys | {'CAMPAIGN', 'LOCALE'}}
            fields = level_values(xml, selected, STEM)
            assert fields.keys() - selected.keys() == internal().keys()
            assert {k: v for k, v in fields.items() if k not in internal()} == selected
            expansion_checks[expansion] = dict(entries=count, excluded_internal_keys=sorted(internal()))
        main_keys = {k for k in sources[STEM] if not k.startswith(tuple(EXPANSIONS))}
        assert main_keys == zh[STEM].keys() and len(main_keys) - 2 == 2420
        assert sources[STEM + '-conversations'].keys() == zh[STEM + '-conversations'].keys()
        root = ET.fromstring(archive.read(f'com/aof/resource/campaign/{STEM}.xml'))
        all_nodes = {n.get('name'): n for n in root.findall('levels')}
        nodes = {k: v for k, v in all_nodes.items() if not k.startswith(tuple(EXPANSIONS))}
        assert set(scope['levels']) == {k.split('.')[0] for k in main_keys if '.' in k}
        images, flags, excluded, counts, commands, triggers, boards = [], [], {}, {}, {}, {}, {}
        for field in ['title', 'description']:
            assert normalize(root.findtext(field)) == normalize(sources[STEM][field])
        for name, node in nodes.items():
            fields = extract(node, name, images, flags)
            keys = {k for k in main_keys if k.startswith(name + '.')}
            assert keys <= fields.keys(), name
            for k in keys:
                assert normalize(fields[k]) == normalize(sources[STEM][k]), k
                if k.endswith('.location.name'):
                    assert '(' + sources[STEM][k] + ')' in zh[STEM][k], k
            excluded.update({k: v for k, v in fields.items() if k not in keys})
            counts[name] = len(keys)
            for t in node.findall('triggers'):
                k = name + '.' + t.get('type')
                assert k not in commands, k
                commands[k] = [dict(command=c.text.strip(), condition=c.get('condition')) for c in t.findall('commands')]
                triggers[k] = dict(t.attrib, commands=commands[k])
            board = node.findtext('board-file')
            if board and board not in boards:
                raw = archive.read('com/aof/resource/board/' + board)
                assert raw.startswith(b'BAT-ZIP-')
                data = zlib.decompress(raw[8:])
                assert data.startswith(bytes.fromhex('aced0005'))
                boards[board] = {g: data.count(b'\x74' + len(g).to_bytes(2, 'big') + g.encode())
                    for g in groups if b'\x74' + len(g).to_bytes(2, 'big') + g.encode() in data}
        assert sum(counts.values()) + 2 == 2420
        hidden_labels = {'LevelDarkCastle01.location.name', 'LevelGlobalEventsRatmenCampaign00.location.name'}
        assert all((k.endswith('.text') and nodes[k.split('.')[0]].get('type') == 'battle')
                   or (k in hidden_labels and nodes[k.split('.')[0]].get('type') == 'hidden') for k in excluded)
        dialogues, trigger_refs = {}, {}
        for g in groups:
            node = ET.fromstring(archive.read('com/aof/resource/conversation/' + g + '.xml'))
            assert not node.findall('.//commands'), g
            fields = extract(node, g, images, flags)
            assert fields.keys() == {k for k in sources[STEM + '-conversations'] if k.startswith(g + '.')}, g
            for k, v in fields.items():
                assert normalize(v) == normalize(sources[STEM + '-conversations'][k]), k
            dialogues[g] = len(fields)
            refs = [dict(r.attrib) for r in node.findall('.//trigger-ref')]
            if refs:
                trigger_refs[g] = refs
        assert sum(dialogues.values()) == 1290
        choices = {k: v for k, v in triggers.items() if '.on-select-' in k}
        tasks = {k: v for k, v in triggers.items() if '.on-battle-task-' in k}
        deadlines = 0
        for k, task in tasks.items():
            match = re.search(r'\$\{battle-turn-number\}LESS_EQUAL_(\d+)', task.get('condition', ''))
            if match:
                label = zh[STEM][k.replace('.on-battle-task-', '.triggers.on-battle-task-') + '.text']
                assert f'第{match[1]}回合结束前' in label, (k, label)
                deadlines += 1
        explicit, follow, dynamic = {}, {}, {}
        for k, items in commands.items():
            for item in items:
                c = item['command']
                for g in re.findall(r'(?:ConversationOn[A-Za-z]+,|play-conversation\s+)([A-Za-z0-9_]+)', c):
                    assert g in available, (k, g)
                    explicit.setdefault(g, []).append(k)
                for dest in re.findall(r'(?:goto|unlock-level)\s+(Level[A-Za-z0-9_]+)', c):
                    if dest not in all_nodes:
                        follow.setdefault(dest, []).append(k)
                if c.startswith('goto ${'):
                    dynamic.setdefault(k, []).append(c)
        # Validate shared ratmen base choices and externally defined dialogue triggers.
        base = ET.fromstring(archive.read('com/aof/resource/campaign/level/shared/ratmen-base.xml'))
        shared = read(ROOT / 'source/aof-data/shared-en.properties', 'cp1252')
        base_counts, base_triggers = {}, {}
        for node in base.iter('levels'):
            name = node.get('name')
            fields = extract(node, name, [], [])
            base_counts[name] = 0
            for k, v in fields.items():
                if k in shared:
                    assert normalize(v) == normalize(shared[k]) and k in runtime, k
                    base_counts[name] += 1
            for t in node.findall('triggers'):
                k = name + '.' + t.get('type')
                base_triggers[k] = dict(t.attrib, commands=[dict(command=c.text.strip(), condition=c.get('condition')) for c in t.findall('commands')])
                for c in t.findall('commands'):
                    for g in re.findall(r'play-conversation\s+([A-Za-z0-9_]+)', c.text):
                        assert g in available, (k, g)
        for refs in trigger_refs.values():
            for ref in refs:
                assert ref['level'] + '.' + ref['type'] in choices.keys() | base_triggers.keys(), ref
                assert ref['level'] + '.triggers.' + ref['type'] + '.text' in runtime, ref
        linked = set(explicit) | {g for b in boards.values() for g in b}
        external = {g: [] for g in groups if g not in linked}
        for path in [args.game / 'data/aof5-ratmen.zip', args.game / 'aof-data.zip', args.game / 'aof.jar']:
            with ZipFile(path) as a:
                for name in a.namelist():
                    if not name.endswith(('.xml', '.class', '.brd')) or '/conversation/' in name or '/test/' in name:
                        continue
                    raw = a.read(name)
                    if name.endswith('.xml'):
                        raw = ET.tostring(ET.fromstring(raw), encoding='utf8')
                    if name.endswith('.brd'):
                        raw = zlib.decompress(raw[8:])
                    for g in external:
                        needle = b'\x74' + len(g).to_bytes(2, 'big') + g.encode() if name.endswith('.brd') else g.encode()
                        if needle in raw:
                            external[g].append(path.name + ':' + name)
        unverified = sorted(g for g, refs in external.items() if not refs)
        assert unverified == ['R03_RatmanAssassin_turn', 'RXX_DarkCastle_Progress_01',
            'RXX_DarkCastle_Progress_02', 'RXX_Lexa_camp3', 'RXX_Please_review_us',
            'RXX_RatmenCampaign_unready', 'RXX_SlaveMarket_gain', 'RXX_Vladamir_damage2']
        assert (len(nodes), len(choices), len(tasks), deadlines) == (177, 103, 49, 37)
        assert (len(boards), sum(sum(v.values()) for v in boards.values())) == (33, 97)
        assert (len(images), len(flags), len(excluded)) == (28, 1, 35)

        def cmds(key):
            return [c['command'] for c in commands[key]]

        # Decisions, rewards, party restoration and the final chapter's actual conditions.
        assert cmds('LevelDarkCastleElvenTower01c.on-battle-task-1') == ['give-items-direct AntiMagicShieldItem MagicCrystalItem']
        assert zh[STEM]['LevelDarkCastleElvenTower01c.triggers.on-battle-task-1.text'].startswith('抗魔盾与魔法水晶：')
        assert cmds('LevelDarkCastleSpecialDelivery01b.on-select-1') == ['goto-world-map']
        final = cmds('LevelDarkCastleSpecialDelivery01b.on-select-2')
        assert final[0] == 'lock-level *' and final[-2:] == ['give-unit-attribute Indulf SpinningWheelItem', 'goto LevelDarkCastleSpecialDelivery01c']
        assert 'set-val ratmen-campaign-darkcastle-capture-state 9' in final
        assert cmds('LevelDarkCastleGoldmineTakeover01g.on-exit')[:3] == ['give-gold 2000', 'remove-units Vladamir false', 'unlock-achievement VampireRagisAchievement']
        assert cmds('LevelDarkCastleLexaHoneymoon01d.on-exit')[:2] == ['retrieve-units-cache B', 'clear-units-cache B']
        assert cmds('LevelDarkCastleLexaHoneymoon01e.on-win')[:2] == ['retrieve-units-cache A', 'clear-units-cache A']
        assert cmds('LevelDarkCastleLexaHoneymoon01f.on-exit') == ['remove-units Sobor false', 'goto LevelDarkCastleLexaHoneymoon01g']
        assert cmds('LevelIndulfAwakens01a.on-exit')[:6] == ['set-val defeat-level-name LevelDefeatLexa',
            'remove-items SpinningWheelItem', 'remove-items ImmortalityBraceletItem',
            'add-units-cache INDULFSLEEP Indulf false', 'remove-units Indulf false',
            'give-unit-attribute Lexa ImmortalityBraceletItem']
        assert triggers['LevelIndulfAwakens01b.on-day']['condition'] == '(${ratmen-campaign-indulf-sleep-counter}GREATER_EQUAL_5)AND(${random}%11==0)'
        assert cmds('LevelIndulfAwakens01b.on-day')[2:5] == ['upgrade-unit [+Hero]Lexa witch', 'give-unit-attribute Lexa BadLuck', 'remove-unit-attribute Lexa Charm']
        assert cmds('LevelIndulfAwakens01c.on-exit')[1:4] == ['set-val defeat-level-name LevelDefeat', 'retrieve-units-cache INDULFSLEEP', 'clear-units-cache INDULFSLEEP']
        assert cmds('LevelDarkCastleReturn01d.on-exit') == ['ask-for-review', 'win-game false', 'unlock-level LevelIndulfPostgame01', 'goto-world-map']
        for name in ['LevelDarkCastleCasinoRecruitment01a', 'LevelDarkCastleCasinoRecruitment01b']:
            key = name + '.on-select-1'
            assert choices[key]['condition'] == '(${gold}GREATER_EQUAL_5000)'
            assert cmds(key) == ['lock-level *', 'give-gold -5000', 'goto LevelDarkCastleCasinoRecruitment01c']
        for name in ['LevelRatmenReunion01d', 'LevelDarkCastleHarpies01c', 'LevelDarkCastleCasinoRecruitment01e']:
            rows = commands[name + '.on-exit']
            assert dict(command='unlock-level LevelDarkCastleCasinoOpeningNight01a', condition='${ratmen-campaign-darkcastle-casino-counter}GREATER_EQUAL_3') in rows
        assert cmds('LevelDarkCastleCasinoOpeningNight01b.on-win') == ['retrieve-units-cache A', 'clear-units-cache A', 'goto LevelDarkCastleCasinoOpeningNight01c']
        assert cmds('LevelDarkCastleCasinoOpeningNight01b.on-lose') == ['goto ${defeat-level-name}']
        assert cmds('LevelDarkCastleCasinoOpeningNight01c.on-exit') == ['unlock-level LevelDarkCastleCasino01', 'goto-world-map']
        assert cmds('LevelDarkCastleCasino01.on-day') == ['set-val ratmen-casino-earnings-available yes']
        assert triggers['LevelDarkCastleCasino01.on-init']['condition'] == "(${ratmen-casino-earnings-available}=='yes')"
        assert cmds('LevelDarkCastleCasino01.on-init')[:2] == ['set-val ratmen-casino-earnings-available no', 'play-conversation RXX_DarkCastleCasino_gold true']
        assert commands['LevelDarkCastleCasino01.on-init'][2:] == [dict(command=f'give-gold {amount}', condition=f'(${{random-per-day}}%4=={i})') for i, amount in enumerate([1000, 1250, 1500, 2500])]
        for i, game in enumerate(['Roulette', 'Cards', 'Dice', 'Cups'], 2):
            assert cmds(f'LevelDarkCastleCasino01.on-select-{i}') == ['set-val return-level-name ${level-name}', f'play-conversation SXX_Game{game}_init_select true']
        stubs = {name: extract(node, name, [], []) for name, node in all_nodes.items() if name not in nodes}
        report = dict(source_sha256=hashes, content_entries=3710, level_counts=counts,
            title_and_description_entries=2, dialogue_counts=dialogues, commands=commands, triggers=triggers,
            choices=choices, battle_tasks=tasks, inclusive_deadlines_checked=deadlines,
            excluded_internal_fields=excluded, source_only_keys_in_main_scope=[], images=images, flags=flags,
            dialogue_trigger_references=trigger_refs, board_dialogue_name_occurrences=boards,
            explicit_dialogue_references=explicit, shared_follow_up_destinations=follow, dynamic_exits=dynamic,
            external_references=external, unverified_reference_groups=unverified,
            shared_base_triggers=base_triggers, shared_base_field_counts=base_counts,
            separate_current_expansion_checks=expansion_checks, enclosing_campaign_expansion_stubs=stubs,
            limits=['Entry coverage is not whole-game or word coverage.',
                    'Script-generated English, actual trigger behavior and layout are not tested.',
                    'External name references are evidence of references, not runtime reachability.'],
            installed=False, in_game_test=False)
        (ROOT / 'inspection/ratmen-complete-xml-validation.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
        print(json.dumps(dict(entries=3710, nodes=len(nodes), content_groups=sum(v > 0 for v in counts.values()),
            dialogues=len(groups), choices=len(choices), tasks=len(tasks), deadlines=deadlines,
            boards=len(boards), board_names=sum(sum(v.values()) for v in boards.values()),
            images=len(images), flags=len(flags), excluded=len(excluded), unverified=unverified,
            base_fields=sum(base_counts.values()), base_choices=sum('.on-select-' in k for k in base_triggers),
            trigger_refs=trigger_refs, follow_up_destinations=sorted(follow)), ensure_ascii=False))


if __name__ == '__main__':
    main()
