"""Audit Forest campaign through the undead crypt and corrupted forest routes."""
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
EXTRA_NODES = '''LevelWorldMapEventsForestCampaign LevelEscape03 LevelPlains02
LevelPlains06a LevelPlains06b LevelSwamp02 LevelUndeadAltar02 LevelSwamp07
LevelDwarvesMines02 LevelUnderground03 LevelDemonTemple02 LevelInsectoidTunnels02
LevelInsectoidTunnels05a LevelInsectoidTunnels05b LevelInsectoidTunnels05c
LevelUndergroundLake02 LevelUndeadCrypt02 LevelCorruptedForest02'''.split()
INTERNAL = {n + '.text' for n in '''LevelForest02 LevelArena02 LevelArena04 LevelArena08
LevelEscape03 LevelEscape05 LevelEscape07 LevelPlains03 LevelPlains07a LevelPlains07b
LevelSwamp03 LevelUndeadAltar03 LevelSwamp08 LevelDwarvesMines03 LevelUnderground04
LevelDemonTemple03 LevelInsectoidTunnels03 LevelInsectoidTunnels06a LevelInsectoidTunnels06b
LevelInsectoidTunnels06c LevelUndergroundLake03 LevelSecretSwamp02 LevelUndeadCrypt03 LevelCorruptedForest04'''.split()}
INTERNAL.add('LevelWorldMapEventsForestCampaign.location.name')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game', type=Path, required=True)
    args = parser.parse_args()
    with contextlib.redirect_stdout(io.StringIO()):
        build = runpy.run_path(str(ROOT / 'build_translation.py'))
    read = build['read_properties']
    scope = json.loads((ROOT / 'translation/campaign-coverage.json').read_text(encoding='utf-8'))['forestcampaign']
    names = scope['levels'] + EXTRA_NODES
    groups = scope['conversation_families']
    assert len(names) == len(set(names)) == 83
    assert len(groups) == 63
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
        assert sum(counts.values()) + 2 == 734
        assert len(zh['forestcampaign']) - 2 == 734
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
        assert sum(dialogue_counts.values()) == len(zh['forestcampaign-conversations']) - 2 == 474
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
        assert set(groups) <= linked, sorted(set(groups) - linked)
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
        report = {'source_sha256': hashes, 'content_entries': 1208, 'source_content_entries': 2086,
                  'level_counts': counts, 'title_and_description_entries': 2, 'dialogue_counts': dialogue_counts,
                  'commands': commands, 'conditions': conditions, 'choices': choices, 'battle_tasks': tasks,
                  'inclusive_deadlines_checked': deadlines, 'excluded_internal_fields': excluded,
                  'source_only_keys_in_scope': [], 'images': images, 'flags': flags,
                  'dialogue_trigger_references': dialogue_trigger_refs,
                  'board_dialogue_name_occurrences': boards, 'explicit_dialogue_references': explicit,
                  'untranslated_follow_up_destinations': follow_ups,
                  'limits': ['Source-entry coverage is not word count or whole-game completion.',
                             'Serialized name and script audits do not verify runtime triggers or layout.',
                             'Later optional branches, arena-return content, endings and expansion gateways remain outside scope.'],
                  'installed': False, 'in_game_test': False}
    (ROOT / 'inspection/forest-batch3-xml-validation.json').write_bytes((json.dumps(report, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
    print(json.dumps({'entries': 1208, 'xml_nodes': len(names), 'content_groups': sum(v > 0 for v in counts.values()),
                      'dialogue_groups': len(groups), 'choices': len(choices), 'tasks': len(tasks), 'deadlines': deadlines,
                      'boards': len(boards), 'board_name_occurrences': sum(sum(v.values()) for v in boards.values()),
                      'images': len(images), 'flags': len(flags), 'dialogue_trigger_refs': dialogue_trigger_refs,
                      'follow_ups': follow_ups}, ensure_ascii=False))


if __name__ == '__main__':
    main()
