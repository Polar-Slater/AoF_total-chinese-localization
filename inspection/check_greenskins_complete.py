"""Audit all Greenskins campaign translations against the installed source archives."""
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
INTERNAL = '''LevelCaravan03 LevelChieftain04 LevelClan02b LevelDemonsInvasion04
LevelDragonCave03 LevelDragonCave06 LevelDragonCave07 LevelDwarvenMines03
LevelGoblinAssassins03 LevelIceland03 LevelLabyrinth04b LevelLabyrinth09b
LevelLabyrinth13b LevelMagesAndDemons03b LevelSecretChessboard02
LevelSecretDwarvenTavern02 LevelSecretNuclearGoblinSappers02
LevelSecretWyverncastleNinja03 LevelUndeadNight02b LevelUndeadServants03b
LevelVillage02 LevelWyverncastle04 LevelWyverncastle04b LevelWyverncastle06'''.split()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game', type=Path, required=True)
    args = parser.parse_args()
    with contextlib.redirect_stdout(io.StringIO()):
        build = runpy.run_path(str(ROOT / 'build_translation.py'))
    read = build['read_properties']
    sources, translated, hashes = {}, {}, {}
    available = {k.split('.conversations.')[0] for v in build['runtime_values'].values()
                 for k in v if '.conversations.' in k}
    with ZipFile(args.game / 'data/aof2-greenskins.zip') as archive:
        for stem in ['greenskinscampaign', 'greenskinscampaign-conversations']:
            p = ROOT / f'source/aof2-greenskins/{stem}-en.properties'
            assert p.read_bytes() == archive.read('com/aof/resource/text/i18n/' + p.name)
            hashes[p.name] = hashlib.sha256(p.read_bytes()).hexdigest()
            sources[stem] = read(p, 'cp1252')
            translated[stem] = read(ROOT / f'translation/{stem}-zh.properties')
            assert sources[stem].keys() == translated[stem].keys(), stem
            for key, value in sources[stem].items():
                assert re.findall(r'<[^>]+>', value) == re.findall(r'<[^>]+>', translated[stem][key]), key
        source = sources['greenskinscampaign']
        zh = translated['greenskinscampaign']
        campaign = ET.fromstring(archive.read('com/aof/resource/campaign/greenskinscampaign.xml'))
        nodes = {n.get('name'): n for n in campaign.findall('levels')}
        fields = {k: campaign.findtext(k) for k in ['title', 'description']}
        images, flags, counts, empty = [], [], {}, {}
        commands, choices, tasks, conditions = {}, {}, {}, {}
        for name, node in nodes.items():
            values = extract(node, name, images, flags)
            fields.update(values)
            counts[name] = len(values.keys() & source.keys())
            if not counts[name]:
                assert node.get('type') == 'shop' or name in ['LevelSecretNuclearGoblinSappers02', 'LevelSecretChessboard02']
                empty[name] = node.get('type')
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
        assert fields.keys() - source.keys() == {n + '.text' for n in INTERNAL}
        assert source.keys() - fields.keys() == {'CAMPAIGN', 'LOCALE'}
        for name in INTERNAL:
            assert nodes[name].get('type') == 'battle'
        for key in fields.keys() & source.keys():
            assert normalize(fields[key]) == normalize(source[key]), key
        for key, value in source.items():
            if key.endswith('.location.name'):
                assert '(' + value + ')' in zh[key], key
        groups = list(dict.fromkeys(k.split('.')[0] for k in sources['greenskinscampaign-conversations'] if '.' in k))
        dialogue_counts, trigger_refs = {}, []
        for group in groups:
            node = ET.fromstring(archive.read('com/aof/resource/conversation/' + group + '.xml'))
            assert not node.findall('.//commands'), group
            values = extract(node, group, images, flags)
            assert values.keys() == {k for k in sources['greenskinscampaign-conversations'] if k.startswith(group + '.')}
            for key, value in values.items():
                assert normalize(value) == normalize(sources['greenskinscampaign-conversations'][key]), key
            dialogue_counts[group] = len(values)
            trigger_refs.extend({'group': group, **ref.attrib} for ref in node.findall('.//trigger-ref'))
        assert len(source) - 2 == 383 and sum(dialogue_counts.values()) == 241
        boards = {}
        for node in nodes.values():
            board = node.findtext('board-file')
            if not board or board in boards:
                continue
            raw = archive.read('com/aof/resource/board/' + board)
            assert raw.startswith(b'BAT-ZIP-')
            data = zlib.decompress(raw[8:])
            assert data.startswith(bytes.fromhex('aced0005'))
            found = {g: data.count(b'\x74' + len(g).to_bytes(2, 'big') + g.encode('ascii')) for g in groups}
            boards[board] = {g: v for g, v in found.items() if v}
        explicit, shared_calls = {}, {}
        for path in archive.namelist():
            if not path.endswith('.xml') or 'campaign/' not in path:
                continue
            xml = ET.fromstring(archive.read(path))
            for c in xml.findall('.//commands'):
                referenced = set(re.findall(r'(?:ConversationOn[A-Za-z]+,|play-conversation\s+)([A-Za-z0-9_]+)', c.text or ''))
                # Random-battle commands carry the opening dialogue as an argument.
                referenced.update(g for g in re.findall(r'\bG(?:XX|\d\d)_[A-Za-z0-9_]+', c.text or '') if g in groups)
                for group in sorted(referenced):
                    if group.startswith('G') or path.endswith('/greenskinscampaign.xml'):
                        assert group in available, (path, group)
                        explicit.setdefault(group, []).append(path)
                        if not path.endswith('/greenskinscampaign.xml'):
                            shared_calls.setdefault(path, []).append({'command': c.text.strip(), 'condition': c.get('condition')})
        base_path = 'com/aof/resource/campaign/level/shared/greenskins-base.xml'
        base = ET.fromstring(archive.read(base_path))
        base_nodes = {n.get('name'): n for n in base.findall('levels')}
        shared_choices = {}
        all_runtime_keys = {k for v in build['runtime_values'].values() for k in v}
        for ref in trigger_refs:
            name, kind = ref['level'], ref['type']
            trigger = base_nodes[name].find(f"triggers[@type='{kind}']")
            assert trigger is not None, ref
            for field in ['text', 'description']:
                if trigger.get(field):
                    assert name + '.triggers.' + kind + '.' + field in all_runtime_keys
            shared_choices[name + '.' + kind] = {**trigger.attrib, 'commands': [c.text.strip() for c in trigger.findall('commands')]}
        assert len(trigger_refs) == 3
        sell = shared_choices['LevelGreenskinsPlayerBase03SlaveMarketHidden.on-select-1']['commands']
        assert sell == ['remove-units-but-heroes ${selected-unit-id} true', 'give-gold (parseInt(${greenskinscampaign-slave-market-price})||0) true', 'goto LevelGreenskinsPlayerBase03SlaveMarket']
        assert shared_choices['LevelGreenskinsPlayerBase03SlaveMarketHidden.on-select-2']['commands'] == ['exec-trigger LevelGreenskinsPlayerBase03SlaveMarket/on-exit']
        assert shared_choices['LevelGreenskinsPlayerBase03SlaveMarketHidden.on-select-3']['commands'] == ['goto LevelGreenskinsPlayerBase03']

        def cmds(key):
            return [c['command'] for c in commands[key]]

        # Check the paths that give choices their meaning, including losing routes.
        choice_targets = {
            'LevelLabyrinth02b': {'1': 'LevelLabyrinth02c', '2': 'LevelLabyrinth03', '5': 'LevelLabyrinthExit'},
            'LevelLabyrinth03': {'1': 'LevelLabyrinth02b', '2': 'LevelLabyrinth04a', '5': 'LevelLabyrinthExit'},
            'LevelLabyrinth05': {'1': '*', '2': 'LevelLabyrinth06', '3': '*', '5': 'LevelLabyrinthExit'},
            'LevelLabyrinth06': {'1': 'LevelLabyrinth07', '2': 'LevelLabyrinth05'},
            'LevelLabyrinth07': {'1': 'LevelLabyrinth08', '2': 'LevelLabyrinth09a', '3': 'LevelLabyrinth06', '5': 'LevelLabyrinthExit'},
            'LevelLabyrinth08': {'1': 'LevelLabyrinth07', '5': 'LevelLabyrinthExit'},
            'LevelLabyrinth11': {'1': 'LevelLabyrinth12', '2': 'LevelLabyrinth12'},
            'LevelLabyrinth12': {'1': 'LevelLabyrinth11', '2': 'LevelLabyrinth13a', '5': 'LevelLabyrinthExit'},
            'LevelWyverncastle03': {'1': 'LevelWyverncastle04', '2': 'LevelWyverncastle04b'},
            'LevelWyverncastle05': {'1': 'LevelWyverncastle06', '2': 'LevelWyverncastle08'}}
        for name, exits in choice_targets.items():
            for index, dest in exits.items():
                assert cmds(name + '.on-select-' + index) == ['goto ' + dest]
        assert cmds('LevelClan02b.on-lose')[1:] == cmds('LevelClan02b.on-win')
        assert cmds('LevelClan02b.on-win')[-1] == 'goto LevelClan03'
        assert 'retrieve-units-cache A' in cmds('LevelClan02b.on-win')
        assert 'give-unit warlock Hurl true' in cmds('LevelClan04.on-exit')
        assert 'give-unit minotaur Taz' in cmds('LevelLabyrinth14.on-exit')
        assert 'give-unit-attribute Katzok PoisonSkinItem' in cmds('LevelSwampWitch01.on-exit')
        assert 'play-conversation GXX_Base_unlocked' in cmds('LevelChieftain05.on-exit')
        assert cmds('LevelWyverncastle04b.on-lose')[-1] == 'goto LevelSecretWyverncastleNinja01'
        assert cmds('LevelWyverncastle04b.on-win')[-1] == 'goto LevelWyverncastle08'
        assert 'give-unit warogre Baol' in cmds('LevelWyverncastle07.on-exit')
        assert cmds('LevelDwarvenMines03.on-lose')[-1] == 'goto LevelSecretDwarvenTavern01'
        assert cmds('LevelSecretDwarvenTavern02.on-win')[-1] == 'goto LevelDwarvenMines05'
        assert cmds('LevelDragonCave01.on-select-1') == ['goto-world-map']
        assert cmds('LevelDragonCave01.on-select-2') == ['lock-level *', 'goto LevelDragonCave02']
        assert cmds('LevelDragonCave02.on-exit')[1:7] == ['add-units-cache B Hurl false', 'remove-units Hurl false', 'add-units-cache B shaman false', 'remove-units shaman false', 'add-units-cache B warlock false', 'remove-units warlock false']
        assert 'retrieve-units-cache B' in cmds('LevelDragonCave03.on-win')
        assert cmds('LevelDragonCave06.on-lose')[-1] == 'goto LevelSecretNuclearGoblinSappers01'
        for name in ['LevelSecretNuclearGoblinSappers02', 'LevelSecretChessboard02']:
            assert cmds(name + '.on-win')[-1] == cmds(name + '.on-lose')[-1]
        assert cmds('LevelTheEnd03.on-exit') == ['ask-for-review', 'win-game false', 'goto-world-map']
        corrected = {
            'LevelDwarvenMines03.on-battle-task-1': ('give-items-direct GoldBarItem', '1块金锭：第8回合结束前赢得战斗'),
            'LevelUndeadServants03b.on-battle-task-1': ('give-items-direct AmuletOfCourageItem', '勇气护符：第10回合结束前杀死死灵法师'),
            'LevelDragonCave03.on-battle-task-1': ('give-items-direct DragonTeethItem', '龙牙：不损失任何单位')}
        for key, (command, label) in corrected.items():
            assert cmds(key) == [command]
            level, trigger = key.split('.', 1)
            assert zh[level + '.triggers.' + trigger + '.text'] == label
        deadlines = []
        for key, task in tasks.items():
            match = re.search(r'\$\{battle-turn-number\}LESS_EQUAL_(\d+)', task.get('condition', ''))
            if match:
                level, trigger = key.split('.', 1)
                assert f'第{match[1]}回合结束前' in zh[level + '.triggers.' + trigger + '.text'], key
                deadlines.append(key)
        linked = set(explicit) | {g for values in boards.values() for g in values}
        unlinked = sorted(set(groups) - linked)
        assert unlinked == ['G04_Razhir_damage', 'G10_Razhir_death', 'GXX_Please_review_us', 'GXX_SlaveMarket_gain']
        base_raw = archive.read(base_path).decode('utf-8-sig')
        comments = re.findall(r'<!--(.*?)-->', base_raw, flags=re.S)
        assert any('play-conversation GXX_SlaveMarket_gain true' in comment for comment in comments)
        report = {
            'source_sha256': hashes, 'level_content_entries': 383, 'dialogue_content_entries': 241,
            'total_content_entries': 624, 'level_group_counts': counts, 'dialogue_group_counts': dialogue_counts,
            'text_free_levels': empty, 'excluded_internal_xml_fields': [n + '.text' for n in INTERNAL],
            'source_only_keys': [], 'source_xml_differences': {}, 'image_only_indices': images,
            'dialogue_flags': flags, 'serialized_board_references': boards, 'explicit_dialogue_references': explicit,
            'groups_without_verified_explicit_reference': unlinked, 'shared_campaign_calls': shared_calls,
            'dialogue_trigger_refs': trigger_refs, 'shared_choices': shared_choices,
            'commented_out_calls': ['play-conversation GXX_SlaveMarket_gain true'],
            'choices': choices, 'tasks': tasks, 'inclusive_deadline_keys': deadlines,
            'script_based_label_corrections': {k: {'command': v[0], 'translation': v[1]} for k, v in corrected.items()},
            'commands': commands, 'trigger_conditions': conditions,
            'limits': ['Resource entry coverage does not establish whole-game localization or resource precedence.',
                       'Serialized names and parsed XML commands do not prove runtime triggering.',
                       'Shared base content remains counted in shared resources, not in these campaign totals.',
                       'Original story discrepancies and hidden outcome routes are retained; gameplay scripts are unchanged.'],
            'installed': False, 'in_game_test': False}
    (ROOT / 'inspection/greenskins-complete-xml-validation.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'entries': 624, 'xml_nodes': len(nodes), 'content_level_groups': sum(v > 0 for v in counts.values()),
                      'dialogue_groups': len(groups), 'boards': len(boards), 'board_name_occurrences': sum(sum(v.values()) for v in boards.values()),
                      'choices': len(choices), 'tasks': len(tasks), 'inclusive_deadlines': len(deadlines), 'images': len(images),
                      'flags': len(flags), 'unlinked': unlinked}, ensure_ascii=False))


if __name__ == '__main__':
    main()
