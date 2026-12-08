"""Audit complete Forest resources, choices, endings and external dialogue dependencies."""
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
INTERNAL = set(['LevelArena02.text', 'LevelArena04.text', 'LevelArena08.text', 'LevelArenaExtra02.text', 'LevelArenaExtra03.text', 'LevelArenaExtra04.text', 'LevelArenaExtra05.text', 'LevelArenaExtra06.text', 'LevelBloodMoon03.text', 'LevelCity03a.text', 'LevelCity03b.text', 'LevelCorruptedForest04.text', 'LevelDemonTemple03.text', 'LevelDwarvesMines03.text', 'LevelEscape03.text', 'LevelEscape05.text', 'LevelEscape07.text', 'LevelForest02.text', 'LevelInsectoidTunnels03.text', 'LevelInsectoidTunnels06a.text', 'LevelInsectoidTunnels06b.text', 'LevelInsectoidTunnels06c.text', 'LevelMagesGuild03.text', 'LevelPlains03.text', 'LevelPlains07a.text', 'LevelPlains07b.text', 'LevelSecretBlackMonolith01.text', 'LevelSecretSwamp02.text', 'LevelSwamp03.text', 'LevelSwamp08.text', 'LevelUndeadAltar03.text', 'LevelUndeadCrypt03.text', 'LevelUnderground04.text', 'LevelUndergroundLake03.text', 'LevelVolcano03.text', 'LevelWorldMapEventsForestCampaign.location.name', 'LevelZellanLab03.text'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game', type=Path, required=True)
    args = parser.parse_args()
    with contextlib.redirect_stdout(io.StringIO()):
        build = runpy.run_path(str(ROOT / 'build_translation.py'))
    read = build['read_properties']
    scope = json.loads((ROOT / 'translation/campaign-coverage.json').read_text(encoding='utf-8'))['forestcampaign']
    groups = scope['conversation_families']
    assert len(groups) == 104
    sources, zh, hashes = {}, {}, {}
    with ZipFile(args.game / 'data/aof3-forest.zip') as archive:
        for stem in ['forestcampaign', 'forestcampaign-conversations']:
            path = ROOT / f'source/aof3-forest/{stem}-en.properties'
            assert path.read_bytes() == archive.read('com/aof/resource/text/i18n/' + path.name)
            hashes[path.name] = hashlib.sha256(path.read_bytes()).hexdigest()
            sources[stem] = read(path, 'cp1252')
            zh[stem] = read(ROOT / f'translation/{stem}-zh.properties')
        root = ET.fromstring(archive.read('com/aof/resource/campaign/forestcampaign.xml'))
        nodes = {n.get('name'): n for n in root.findall('levels')}
        names = list(nodes)
        assert len(names) == 126
        assert set(scope['levels']) == {k.split('.')[0] for k in sources['forestcampaign'] if '.' in k}
        for stem in sources:
            assert sources[stem].keys() == zh[stem].keys(), stem
        images, flags, excluded, counts = [], [], {}, {}
        commands, conditions, choices, tasks = {}, {}, {}, {}
        for field in ['title', 'description']:
            assert normalize(root.findtext(field)) == normalize(sources['forestcampaign'][field])
        for name in names:
            node = nodes[name]
            values = extract(node, name, images, flags)
            keys = {k for k in sources['forestcampaign'] if k.startswith(name + '.')}
            excluded.update({k: v for k, v in values.items() if k not in keys})
            assert keys <= values.keys(), name
            for key in keys:
                assert normalize(values[key]) == normalize(sources['forestcampaign'][key]), key
                assert key in zh['forestcampaign'], key
                if key.endswith('.location.name'):
                    assert '(' + sources['forestcampaign'][key] + ')' in zh['forestcampaign'][key], key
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
        assert sum(counts.values()) + 2 == 1266
        assert len(zh['forestcampaign']) - 2 == 1266
        dialogue_counts, dialogue_trigger_refs = {}, {}
        for group in groups:
            node = ET.fromstring(archive.read('com/aof/resource/conversation/' + group + '.xml'))
            assert not node.findall('.//commands'), group
            refs = [v.text for v in node.findall('.//trigger-ref')]
            if refs:
                dialogue_trigger_refs[group] = refs
            values = extract(node, group, images, flags)
            assert values.keys() == {k for k in sources['forestcampaign-conversations'] if k.startswith(group + '.')}, group
            for key, value in values.items():
                assert normalize(value) == normalize(sources['forestcampaign-conversations'][key]), key
                assert key in zh['forestcampaign-conversations'], key
            dialogue_counts[group] = len(values)
        assert sum(dialogue_counts.values()) == len(zh['forestcampaign-conversations']) - 2 == 820
        all_groups = {k.split('.')[0] for k in sources['forestcampaign-conversations'] if '.' in k}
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
            label = zh['forestcampaign'][key.replace('.on-battle-task-', '.triggers.on-battle-task-') + '.text']
            match = re.search(r'\$\{battle-turn-number\}LESS_EQUAL_(\d+)', task['condition'])
            if match:
                assert f'第{match[1]}回合结束前' in label, (key, label)
                deadlines += 1
        def cmds(key):
            return [v['command'] for v in commands[key]]

        assert cmds('LevelUndeadCrypt01.on-exit') == [
            'lock-level *', 'clear-units-cache A', 'add-units-cache A * true',
            'remove-units-but-heroes * false', 'goto LevelUndeadCrypt02']
        for outcome in ['on-win', 'on-lose']:
            route = cmds('LevelUndeadCrypt03.' + outcome)
            assert route[1:3] == ['retrieve-units-cache A', 'clear-units-cache A']
        assert cmds('LevelUndeadCrypt03.on-lose')[-1] == 'goto LevelUndeadCrypt04'
        assert cmds('LevelUndeadCrypt04.on-exit') == ['goto-world-map']
        assert cmds('LevelCorruptedForest01.on-exit')[1] == 'upgrade-unit [+Hero]Nairi dryadsorceress'
        assert cmds('LevelCorruptedForest04.on-win')[1:4] == [
            'unlock-level LevelBloodMoon01', 'unlock-level LevelCity01', 'unlock-level LevelVolcano01']
        assert cmds('LevelCorruptedForest04.on-lose') == ['goto LevelDefeatCity']
        assert cmds('LevelDefeatCity.on-exit')[-1] == 'end-game'
        assert cmds('LevelCorruptedForest04.on-battle-task-1') == [
            'give-items-direct MagicPotionItem MagicPotionItem MagicPotionItem']
        assert cmds('LevelCorruptedForest04.on-battle-task-2') == ['give-items-direct SacrificialMaskItem']
        # Review the optional captive route and both ending paths.
        assert commands['LevelMagesGuild03.on-win'][1] == {
            'command': 'goto LevelMagesGuild04', 'condition': "${forestcampaign-cathedral-available}!='no'"}
        assert cmds('LevelMagesGuild03.on-win')[-1] == 'goto LevelMagesGuild05'
        assert cmds('LevelMagesGuild04.on-select-1') == ['goto LevelZellanLab01']
        assert cmds('LevelMagesGuild04.on-select-2') == ['goto LevelTheGoodEnd01']
        assert cmds('LevelMagesGuild05.on-exit') == ['goto LevelZellanLab01']
        mage_board = zlib.decompress(archive.read('com/aof/resource/board/F18_Mages_Guild.brd')[8:])
        marker = b'forestcampaign-cathedral-available'
        offset = mage_board.index(marker)
        assert b'SetVariableOnControl' in mage_board[offset - 350:offset]
        assert mage_board[offset + len(marker):].startswith(b'\x74\x00\x03yes')
        assert 'remove-units Nairi false' in cmds('LevelZellanLab01.on-exit')
        assert cmds('LevelTheGoodEnd02.on-exit')[0] == 'unlock-achievement HumanAgainAchievement'
        assert cmds('LevelTheBadEnd01.on-exit')[0] == 'unlock-achievement MonsterForeverAchievement'
        for name in ['LevelTheGoodEnd03', 'LevelTheBadEnd03']:
            assert cmds(name + '.on-exit') == ['ask-for-review', 'win-game false', 'goto-world-map']
        assert cmds('LevelTheBadEnd02.on-exit')[:4] == [
            'remove-units * false', 'retrieve-units-cache A', 'clear-units-cache A', 'remove-units Lexa']
        assert commands['LevelArenaExtra06.on-win'][1] == {
            'command': 'goto LevelArenaExtra06b', 'condition': "${unit-type-dwarflord-count}!='0'"}
        assert cmds('LevelArenaExtra06b.on-exit') == [
            'retrieve-units-cache A', 'clear-units-cache A', 'give-item EndlessPurseItem', 'goto-world-map']
        for name in ['LevelElementalist01', 'LevelWerewolf01']:
            assert cmds(name + '.on-select-1')[0].startswith('open-page https://store.steampowered.com/app/')
            assert cmds(name + '.on-select-1')[-1] == 'goto-world-map'
            assert cmds(name + '.on-select-2') == ['goto-world-map']

        # Shared-base text remains part of shared totals. Only verify its dependencies here.
        base = ET.fromstring(archive.read('com/aof/resource/campaign/level/shared/forest-base.xml'))
        all_runtime_keys = {k for v in build['runtime_values'].values() for k in v}
        shared_source = read(ROOT / 'source/aof-data/shared-en.properties', 'cp1252')
        base_choices, base_fields_checked = {}, 0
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
                if trigger.get('type').startswith('on-select-'):
                    base_choices[key] = {**trigger.attrib, 'commands': cmd}
                for text in cmd:
                    for group in re.findall(r'play-conversation\s+([A-Za-z0-9_]+)', text):
                        assert group in available, (key, group)
        for name in ['LevelForestPlayerBase02', 'LevelForestPlayerBase03']:
            spring = base_choices[name + '.on-select-3']
            assert spring['commands'][1:3] == [
                'remove-unit-permanent-wounds * 1', 'play-conversation FXX_NatureSpring_heal true']
            assert spring['condition'] == "${nature-spring-available}!='no'"

        # Search parsed active XML and production class literals for supplemental groups.
        external = {g: [] for g in initially_unlinked}
        for path in [args.game / 'data/aof3-forest.zip', args.game / 'aof-data.zip', args.game / 'aof.jar']:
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
        assert unverified == ['FXX_Please_review_us']
        assert set(follow_ups) == {'LevelForestPlayerBase01'}
        assert len(choices) == 25 and len(tasks) == 44 and deadlines == 41
        report = {'source_sha256': hashes, 'content_entries': 2086, 'source_content_entries': 2086,
                  'level_counts': counts, 'title_and_description_entries': 2, 'dialogue_counts': dialogue_counts,
                  'commands': commands, 'conditions': conditions, 'choices': choices, 'battle_tasks': tasks,
                  'inclusive_deadlines_checked': deadlines, 'excluded_internal_fields': excluded,
                  'source_only_keys_in_scope': [], 'images': images, 'flags': flags,
                  'dialogue_trigger_references': dialogue_trigger_refs,
                  'board_dialogue_name_occurrences': boards, 'explicit_dialogue_references': explicit,
                  'shared_follow_up_destinations': follow_ups,
                  'external_references': external, 'unverified_reference_groups': unverified,
                  'shared_base_choices': base_choices, 'shared_base_fields_checked': base_fields_checked,
                  'limits': ['Source-entry coverage is not word count or whole-game completion.',
                             'Serialized name and script audits do not verify runtime triggers or layout.',
                             'Source coverage excludes script-generated English and does not establish dynamic trigger behavior.'],
                  'installed': False, 'in_game_test': False}
    (ROOT / 'inspection/forest-complete-xml-validation.json').write_bytes((json.dumps(report, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
    print(json.dumps({'entries': 2086, 'xml_nodes': len(names), 'content_groups': sum(v > 0 for v in counts.values()),
                      'dialogue_groups': len(groups), 'choices': len(choices), 'tasks': len(tasks), 'deadlines': deadlines,
                      'boards': len(boards), 'board_name_occurrences': sum(sum(v.values()) for v in boards.values()),
                      'images': len(images), 'flags': len(flags), 'dialogue_trigger_refs': dialogue_trigger_refs,
                      'follow_ups': follow_ups, 'unverified': unverified, 'base_choices': len(base_choices)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
