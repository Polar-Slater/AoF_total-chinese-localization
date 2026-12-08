"""Audit complete Dwarves resources, choices, endings and external dialogue dependencies."""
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
INTERNAL = set(['LevelBridge03.text', 'LevelCemetery03a.text', 'LevelCemetery03b.text', 'LevelCrypt03.text', 'LevelCrypt06.text', 'LevelCrypt06b.text', 'LevelDragonCave03.text', 'LevelElementalsLake03.text', 'LevelEntranceHall03.text', 'LevelForest03a.text', 'LevelForest03b.text', 'LevelForest07a.text', 'LevelForest07b.text', 'LevelHarpiesLair03.text', 'LevelHarpiesLair05.text', 'LevelMerchant02.text', 'LevelMerchant05.text', 'LevelSecretMoria01.text', 'LevelSewers02.text', 'LevelSewers05a.text', 'LevelSewers05b.text', 'LevelSewers07.text', 'LevelSewers09.text', 'LevelSewersExtra03.text', 'LevelSiege03.text', 'LevelSiege06.text', 'LevelSoulsCollector03.text', 'LevelSpiderCave03.text', 'LevelTavern04.text', 'LevelTavern06.text', 'LevelThroneRoom03.text', 'LevelTower03.text', 'LevelTower04.text', 'LevelTreasureVault03.text', 'LevelUndeadTunnel03.text', 'LevelUnderground04.text', 'LevelWarehouse03.text', 'LevelWorldMapEventsDwarvesCampaign.location.name'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game', type=Path, required=True)
    args = parser.parse_args()
    with contextlib.redirect_stdout(io.StringIO()):
        build = runpy.run_path(str(ROOT / 'build_translation.py'))
    read = build['read_properties']
    scope = json.loads((ROOT / 'translation/campaign-coverage.json').read_text(encoding='utf-8'))['dwarvescampaign']
    groups = scope['conversation_families']
    assert len(groups) == 79
    sources, zh, hashes = {}, {}, {}
    with ZipFile(args.game / 'data/aof3-dwarves.zip') as archive:
        for stem in ['dwarvescampaign', 'dwarvescampaign-conversations']:
            path = ROOT / f'source/aof3-dwarves/{stem}-en.properties'
            assert path.read_bytes() == archive.read('com/aof/resource/text/i18n/' + path.name)
            hashes[path.name] = hashlib.sha256(path.read_bytes()).hexdigest()
            sources[stem] = read(path, 'cp1252')
            zh[stem] = read(ROOT / f'translation/{stem}-zh.properties')
        root = ET.fromstring(archive.read('com/aof/resource/campaign/dwarvescampaign.xml'))
        nodes = {n.get('name'): n for n in root.findall('levels')}
        names = list(nodes)
        assert len(names) == 142
        assert set(scope['levels']) == {k.split('.')[0] for k in sources['dwarvescampaign'] if '.' in k}
        for stem in sources:
            assert sources[stem].keys() == zh[stem].keys(), stem
        images, flags, excluded, counts = [], [], {}, {}
        commands, conditions, choices, tasks = {}, {}, {}, {}
        for field in ['title', 'description']:
            assert normalize(root.findtext(field)) == normalize(sources['dwarvescampaign'][field])
        for name in names:
            node = nodes[name]
            values = extract(node, name, images, flags)
            keys = {k for k in sources['dwarvescampaign'] if k.startswith(name + '.')}
            excluded.update({k: v for k, v in values.items() if k not in keys})
            assert keys <= values.keys(), name
            for key in keys:
                assert normalize(values[key]) == normalize(sources['dwarvescampaign'][key]), key
                assert key in zh['dwarvescampaign'], key
                if key.endswith('.location.name'):
                    assert '(' + sources['dwarvescampaign'][key] + ')' in zh['dwarvescampaign'][key], key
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
        assert sum(counts.values()) + 2 == 981
        assert len(zh['dwarvescampaign']) - 2 == 981
        dialogue_counts, dialogue_trigger_refs = {}, {}
        for group in groups:
            node = ET.fromstring(archive.read('com/aof/resource/conversation/' + group + '.xml'))
            assert not node.findall('.//commands'), group
            refs = [dict(v.attrib) for v in node.findall('.//trigger-ref')]
            if refs:
                dialogue_trigger_refs[group] = refs
            values = extract(node, group, images, flags)
            assert values.keys() == {k for k in sources['dwarvescampaign-conversations'] if k.startswith(group + '.')}, group
            for key, value in values.items():
                assert normalize(value) == normalize(sources['dwarvescampaign-conversations'][key]), key
                assert key in zh['dwarvescampaign-conversations'], key
            dialogue_counts[group] = len(values)
        assert sum(dialogue_counts.values()) == len(zh['dwarvescampaign-conversations']) - 2 == 671
        all_groups = {k.split('.')[0] for k in sources['dwarvescampaign-conversations'] if '.' in k}
        boards = {}
        for name in names:
            board = nodes[name].findtext('board-file')
            if not board or board in boards:
                continue
            raw = archive.read('com/aof/resource/board/' + board)
            assert raw.startswith(b'BAT-ZIP-')
            data = zlib.decompress(raw[8:])
            assert data.startswith(bytes.fromhex('aced0005'))
            found = {g: data.count(b'\x74' + len(g).to_bytes(2, 'big') + g.encode('ascii')) for g in all_groups}
            boards[board] = {g: n for g, n in found.items() if n}
            assert set(boards[board]) <= set(groups), board
        available = {k.split('.conversations.')[0] for v in build['runtime_values'].values() for k in v if '.conversations.' in k}
        explicit, follow_ups = {}, {}
        for key, values in commands.items():
            for value in values:
                command = value['command']
                for group in re.findall(r'(?:ConversationOn[A-Za-z]+,|play-conversation\s+)([A-Za-z0-9_]+)', command):
                    assert group in available, (key, group)
                    explicit.setdefault(group, []).append(key)
                for dest in re.findall(r'(?:goto|unlock-level)\s+(Level[A-Za-z0-9_]+)', command):
                    if dest not in names:
                        follow_ups.setdefault(dest, []).append(key)
        linked = set(explicit) | {g for v in boards.values() for g in v}
        initially_unlinked = sorted(set(groups) - linked)
        deadlines = 0
        for key, task in tasks.items():
            label = zh['dwarvescampaign'][key.replace('.on-battle-task-', '.triggers.on-battle-task-') + '.text']
            match = re.search(r'\$\{battle-turn-number\}LESS_EQUAL_(\d+)', task['condition'])
            if match:
                assert f'第{match[1]}回合结束前' in label, (key, label)
                deadlines += 1
        def cmds(key):
            return [v['command'] for v in commands[key]]

        # Confirm story choices and the rescue/ending routes, independently of translated prose.
        expected_choices = {
            'LevelMerchant03.on-select-1': 'goto LevelMerchant04',
            'LevelTavern05.on-select-1': 'goto LevelTavern06',
            'LevelTavern05.on-select-2': 'goto LevelTavern07',
            'LevelForest01.on-select-1': 'goto LevelForest02a',
            'LevelForest01.on-select-2': 'goto LevelForest02b',
            'LevelBridge01.on-select-1': 'goto LevelBridge02',
            'LevelCemetery01.on-select-1': 'goto LevelCemetery02a',
            'LevelCemetery01.on-select-2': 'goto LevelCemetery02b',
            'LevelCrypt01.on-select-2': 'goto LevelCrypt02',
        }
        for key, dest in expected_choices.items():
            assert cmds(key)[-1] == dest, key
        assert cmds('LevelForest08a.on-select-1')[:2] == ['give-gold -500', 'unlock-level LevelDragonCave01']
        assert choices['LevelForest08a.on-select-1']['condition'] == '${gold}GREATER_EQUAL_500'
        assert 'unlock-level LevelDragonCave01' not in cmds('LevelForest08a.on-select-2')
        assert cmds('LevelBridge01.on-select-2') == [
            'give-unit-experience * 75', 'lock-level *', 'give-unit-experience * 75',
            'unlock-level LevelUnderground01', 'goto-world-map']
        assert cmds('LevelThroneRoom04.on-exit') == [
            'unlock-level LevelUndeadTunnel01', 'set-val player-base-level 1',
            'unlock-level LevelDwarvesPlayerBase01', 'play-conversation DXX_Base_unlocked', 'goto-world-map']
        assert cmds('LevelSiege04.on-exit') == ['give-veteran cannon', 'goto LevelSiege05']
        assert cmds('LevelCrypt06.on-lose') == [
            'unlock-achievement BattleLostAchievement', 'remove-units * false',
            'retrieve-units-cache A', 'clear-units-cache A', 'goto LevelCrypt06b']
        assert cmds('LevelCrypt06b.on-lose') == ['goto LevelDefeatVampireCrypt']
        for key in ['LevelCrypt06.on-win', 'LevelCrypt06b.on-win']:
            assert cmds(key)[-1] == 'goto LevelTheEnd01'
        assert commands['LevelTheEnd01.on-exit'] == [
            {'command': 'goto LevelTheBadEnd01', 'condition': "${hero-Gilrock-type}=='dwarfmutant'"},
            {'command': 'goto LevelTheGoodEnd01', 'condition': None}]
        assert conditions['LevelWorldMapEventsDwarvesCampaign.on-day'] == "(${hero-Gilrock-type}=='dwarfmutant')"
        assert 'play-conversation DXX_Gilrock_mutated' in cmds('LevelWorldMapEventsDwarvesCampaign.on-day')
        for name in ['LevelTheGoodEnd01', 'LevelTheBadEnd02']:
            assert cmds(name + '.on-exit') == ['ask-for-review', 'win-game false', 'goto-world-map']
        assert 'give-unit dwarfghost Grandpa' in cmds('LevelSecretGrandpa01.on-exit')
        assert cmds('LevelMerchant05.on-lose')[-1] == 'goto LevelSecretGrandpa01'
        assert cmds('LevelUnderground04.on-lose')[-1] == 'goto LevelSecretMoria01'
        assert 'unlock-level LevelEntranceHall01' in cmds('LevelSecretMoria01.on-win')
        assert 'exchange-items SoulCollector4Item SoulCollector5Item 99' in cmds('LevelSoulsCollector03.on-win')
        assert cmds('LevelCrypt04.on-exit') == [
            'remove-unit-attribute * RadiatingStoneItem', 'clear-items-cache RadiatingStoneItem',
            'add-units-cache C Gilrock false', 'remove-units Gilrock false',
            'add-units-cache A * false', 'remove-units * false',
            'retrieve-units-cache C', 'goto LevelCrypt05']
        for name in ['LevelElementalist01', 'LevelWerewolf01']:
            assert cmds(name + '.on-select-1')[0].startswith('open-page https://store.steampowered.com/app/')
            assert cmds(name + '.on-select-1')[-1] == 'goto-world-map'
            assert cmds(name + '.on-select-2') == ['goto-world-map']

        # Shared-base text remains part of shared totals. Only verify its dependencies here.
        base = ET.fromstring(archive.read('com/aof/resource/campaign/level/shared/dwarves-base.xml'))
        all_runtime_keys = {k for v in build['runtime_values'].values() for k in v}
        shared_source = read(ROOT / 'source/aof-data/shared-en.properties', 'cp1252')
        base_choices, base_fields_checked, base_commands = {}, 0, {}
        for node in base.findall('levels'):
            name = node.get('name')
            values = extract(node, name, [], [])
            for key, value in values.items():
                if key in shared_source:
                    assert normalize(value) == normalize(shared_source[key]), key
                    assert key in all_runtime_keys, key
                    base_fields_checked += 1
            for trigger in node.findall('triggers'):
                key = name + '.' + trigger.get('type')
                cmd = [c.text.strip() for c in trigger.findall('commands')]
                base_commands[key] = [{'command': c.text.strip(), 'condition': c.get('condition')}
                                      for c in trigger.findall('commands')]
                if trigger.get('type').startswith('on-select-'):
                    base_choices[key] = {**trigger.attrib, 'commands': cmd}
                for text in cmd:
                    for group in re.findall(r'play-conversation\s+([A-Za-z0-9_]+)', text):
                        assert group in available, (key, group)
        assert dialogue_trigger_refs == {'DXX_Taxes_select': [
            {'type': 'on-select-1', 'level': 'LevelDwarvesPlayerBasePaladinTaxesSelect'},
            {'type': 'on-select-2', 'level': 'LevelDwarvesPlayerBasePaladinTaxesSelect'}]}
        for refs in dialogue_trigger_refs.values():
            for ref in refs:
                assert ref['level'] + '.' + ref['type'] in base_choices
        tax_prefix = 'LevelDwarvesPlayerBasePaladinTaxesSelect.'
        assert base_choices[tax_prefix + 'on-select-1']['commands'] == [
            'set-val dwarves-campaign-taxes-battle-available no',
            'goto LevelDwarvesPlayerBasePaladinTaxesBattle']
        assert base_choices[tax_prefix + 'on-select-2']['commands'] == [
            'give-gold -2000', 'set-val dwarves-campaign-taxes-battle-available no',
            'goto LevelDwarvesPlayerBase03']
        assert base_commands['LevelDwarvesPlayerBasePaladinTaxesBattle.on-win'] == [
            {'command': 'goto LevelDwarvesPlayerBase03', 'condition': None}]
        assert base_commands['LevelDwarvesPlayerBasePaladinTaxesBattle.on-lose'] == [
            {'command': 'goto ${defeat-level-name}', 'condition': None}]
        for name in ['LevelDwarvesPlayerBase02', 'LevelDwarvesPlayerBase03']:
            daily = base_commands[name + '.on-day']
            assert daily[0]['command'] == 'play-conversation DXX_GemsMine_gain true'
            assert len(daily) == 6
        assert 'give-regular hydramechanical' in base_choices['LevelDwarvesPlayerBase01.on-select-3']['commands']
        assert 'upgrade-unit [+Hero]Fin archmage' in base_choices['LevelDwarvesPlayerBase02.on-select-4']['commands']
        base_boards = {}
        for field in base.findall('.//board-file'):
            raw = archive.read('com/aof/resource/board/' + field.text)
            assert raw.startswith(b'BAT-ZIP-')
            data = zlib.decompress(raw[8:])
            assert data.startswith(bytes.fromhex('aced0005'))
            base_boards[field.text] = {g: data.count(b'\x74' + len(g).to_bytes(2, 'big') + g.encode('ascii'))
                                       for g in groups if g.encode('ascii') in data}
        # Search parsed active XML and production class literals for supplemental groups.
        external = {g: [] for g in initially_unlinked}
        for path in [args.game / 'data/aof3-dwarves.zip', args.game / 'aof-data.zip', args.game / 'aof.jar']:
            with ZipFile(path) as resource:
                for filename in resource.namelist():
                    if not filename.endswith(('.xml', '.class')) or '/conversation/' in filename or '/test/' in filename:
                        continue
                    raw = resource.read(filename)
                    if filename.endswith('.xml'):
                        raw = ET.tostring(ET.fromstring(raw), encoding='utf-8')
                    for group in external:
                        if group.encode('ascii') in raw:
                            external[group].append(path.name + ':' + filename)
        unverified = sorted(g for g, locations in external.items() if not locations)
        assert unverified == ['D07_Couch_damage', 'DXX_Please_review_us']
        # Search every board in this archive as well, including the shared tax battle.
        all_board_count = 0
        for filename in archive.namelist():
            if filename.endswith('.brd'):
                raw = archive.read(filename)
                assert raw.startswith(b'BAT-ZIP-')
                data = zlib.decompress(raw[8:])
                all_board_count += 1
                for group in unverified:
                    assert group.encode('ascii') not in data, (group, filename)
        assert set(follow_ups) == {'LevelDwarvesPlayerBase01'}
        assert len(choices) == 23 and len(tasks) == 59 and deadlines == 42
        report = {'source_sha256': hashes, 'content_entries': 1652, 'source_content_entries': 1652,
                  'level_counts': counts, 'title_and_description_entries': 2, 'dialogue_counts': dialogue_counts,
                  'commands': commands, 'conditions': conditions, 'choices': choices, 'battle_tasks': tasks,
                  'inclusive_deadlines_checked': deadlines, 'excluded_internal_fields': excluded,
                  'source_only_keys_in_scope': [], 'images': images, 'flags': flags,
                  'dialogue_trigger_references': dialogue_trigger_refs,
                  'board_dialogue_name_occurrences': boards, 'explicit_dialogue_references': explicit,
                  'shared_follow_up_destinations': follow_ups,
                  'external_references': external, 'unverified_reference_groups': unverified,
                  'shared_base_choices': base_choices, 'shared_base_fields_checked': base_fields_checked,
                  'shared_base_commands': base_commands, 'shared_base_boards': base_boards,
                  'archive_boards_checked_for_unverified_groups': all_board_count,
                  'limits': ['Source-entry coverage is not word count or whole-game completion.',
                             'Serialized name and script audits do not verify runtime triggers or layout.',
                             'Source coverage excludes script-generated English and does not establish dynamic trigger behavior.'],
                  'installed': False, 'in_game_test': False}
    (ROOT / 'inspection/dwarves-complete-xml-validation.json').write_bytes((json.dumps(report, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
    print(json.dumps({'entries': 1652, 'xml_nodes': len(names), 'content_groups': sum(v > 0 for v in counts.values()),
                      'dialogue_groups': len(groups), 'choices': len(choices), 'tasks': len(tasks), 'deadlines': deadlines,
                      'boards': len(boards), 'board_name_occurrences': sum(sum(v.values()) for v in boards.values()),
                      'images': len(images), 'flags': len(flags), 'dialogue_trigger_refs': dialogue_trigger_refs,
                      'follow_ups': follow_ups, 'unverified': unverified, 'base_choices': len(base_choices)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
