"""Check complete Chaos resources, choices, outcomes and dialogue links against local archives."""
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
INTERNAL = '''LevelAlchemistLab02 LevelAlchemistLab02b LevelAncientCrypt03 LevelAncientCrypt05
LevelArena03 LevelChimerasAttack02b LevelFortWolfholt02b LevelFriendsFromHell02b
LevelKnightPercival02b LevelNitriko02 LevelPortal02 LevelQueenOfHell04 LevelQueenOfHell06
LevelRedcastle03b LevelSecretDulcoSwamps01 LevelSecretFortWolfholt02 LevelSecretOutbreak02
LevelSwamps04 LevelSwamps08b LevelSwamps10 LevelTheEnd03 LevelTower02 LevelTunnels02
LevelUndeadValley03 LevelVillage03'''.split()
REWARD_KEY = 'LevelQueenOfHell06.triggers.on-battle-task-1.text'

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game', type=Path, required=True)
    args = parser.parse_args()
    with contextlib.redirect_stdout(io.StringIO()):
        build = runpy.run_path(str(ROOT / 'build_translation.py'))
    read = build['read_properties']
    source, translated, hashes = {}, {}, {}
    with ZipFile(args.game / 'data/aof2-chaos.zip') as archive:
        for stem in ['chaoscampaign', 'chaoscampaign-conversations']:
            p = ROOT / f'source/aof2-chaos/{stem}-en.properties'
            assert p.read_bytes() == archive.read('com/aof/resource/text/i18n/' + p.name), ('Stale source', stem)
            hashes[p.name] = hashlib.sha256(p.read_bytes()).hexdigest()
            source[stem] = read(p, 'cp1252')
            translated[stem] = read(ROOT / f'translation/{stem}-zh.properties')
            assert source[stem].keys() == translated[stem].keys(), ('Missing/extra keys', stem)
        campaign = ET.fromstring(archive.read('com/aof/resource/campaign/chaoscampaign.xml'))
        nodes = {n.get('name'): n for n in campaign.findall('levels')}
        fields = {k: campaign.findtext(k) for k in ['title', 'description']}
        images, flags, counts, empty = [], [], {}, {}
        commands, choices, tasks, conditions = {}, {}, {}, {}
        for name, node in nodes.items():
            values = extract(node, name, images, flags)
            fields.update(values)
            counts[name] = len(values.keys() & source['chaoscampaign'].keys())
            if not counts[name]:
                assert node.get('type') == 'shop' or name in ['LevelSecretOutbreak02', 'LevelSecretFortWolfholt02', 'LevelSecretDulcoSwamps01']
                empty[name] = node.get('type')
            for trigger in node.findall('triggers'):
                key = name + '.' + trigger.get('type')
                commands[key] = [{'command': c.text.strip(), 'condition': c.get('condition')} for c in trigger.findall('commands')]
                if trigger.get('condition'):
                    conditions[key] = trigger.get('condition')
                if trigger.get('type').startswith('on-select-'):
                    choices[key] = {**trigger.attrib, 'commands': commands[key]}
                if trigger.get('type').startswith('on-battle-task-'):
                    tasks[key] = {**trigger.attrib, 'commands': commands[key]}
        assert fields.keys() - source['chaoscampaign'].keys() == {n + '.text' for n in INTERNAL}
        assert source['chaoscampaign'].keys() - fields.keys() == {'CAMPAIGN', 'LOCALE'}
        for n in INTERNAL:
            assert nodes[n].get('type') == 'battle'
        mismatches = {}
        for key in fields.keys() & source['chaoscampaign'].keys():
            if normalize(fields[key]) != normalize(source['chaoscampaign'][key]):
                mismatches[key] = {'properties': source['chaoscampaign'][key], 'xml': fields[key]}
        assert mismatches == {REWARD_KEY: {'properties': 'Conclave Amulet: Win battle before turn six', 'xml': 'Hellish Candle: Win battle before turn six'}}
        assert translated['chaoscampaign'][REWARD_KEY] == '地狱蜡烛：在第6回合结束前获胜'
        groups = list(dict.fromkeys(k.split('.')[0] for k in source['chaoscampaign-conversations'] if '.' in k))
        dialogue_counts = {}
        for group in groups:
            node = ET.fromstring(archive.read('com/aof/resource/conversation/' + group + '.xml'))
            assert not node.findall('.//commands'), ('Dialogue commands require review', group)
            values = extract(node, group, images, flags)
            assert values.keys() == {k for k in source['chaoscampaign-conversations'] if k.startswith(group + '.')}
            for k, v in values.items():
                assert normalize(v) == normalize(source['chaoscampaign-conversations'][k]), ('Dialogue XML/source mismatch', k)
            dialogue_counts[group] = len(values)
        assert len(source['chaoscampaign']) - 2 == 487 and sum(dialogue_counts.values()) == 402
        for k, v in source['chaoscampaign'].items():
            if k.endswith('.location.name'):
                assert '(' + v + ')' in translated['chaoscampaign'][k], ('Location spelling', k)
        boards = {}
        for n in nodes.values():
            board = n.findtext('board-file')
            if not board or board in boards:
                continue
            raw = archive.read('com/aof/resource/board/' + board)
            assert raw.startswith(b'BAT-ZIP-')
            data = zlib.decompress(raw[8:])
            assert data.startswith(bytes.fromhex('aced0005'))
            found = {g: data.count(b'\x74' + len(g).to_bytes(2, 'big') + g.encode('ascii')) for g in groups}
            boards[board] = {g: count for g, count in found.items() if count}
        available = {k.split('.conversations.')[0] for values in build['runtime_values'].values() for k in values if '.conversations.' in k}
        explicit, shared_calls = {}, {}
        for name in archive.namelist():
            if not name.endswith('.xml') or 'campaign/' not in name:
                continue
            xml = ET.fromstring(archive.read(name))
            found = []
            for c in xml.findall('.//commands'):
                for group in re.findall(r'(?:ConversationOn[A-Za-z]+,|play-conversation\s+)(C[A-Za-z0-9_]+)', c.text or ''):
                    assert group in available, ('Untranslated dependency', name, group)
                    explicit.setdefault(group, []).append(name)
                    found.append(c.text.strip())
            if found and name != 'com/aof/resource/campaign/chaoscampaign.xml':
                shared_calls[name] = found
        def cmds(key):
            return [c['command'] for c in commands[key]]
        assert cmds('LevelAncientCrypt04.on-select-1') == ['goto LevelAncientCrypt05']
        assert cmds('LevelAncientCrypt04.on-select-2') == ['goto LevelAncientCrypt07']
        assert cmds('LevelAncientCrypt06.on-select-1') == ['upgrade-unit [+Hero]Sir_Percival blackknight', 'set-val percival-conversation-portrait chaoscampaign-percival-blackknight.png', 'give-unit-attribute Sir_Percival CursedSwordItem', 'play-conversation CXX_Percival_transformed', 'goto LevelAncientCrypt07']
        assert cmds('LevelAncientCrypt06.on-select-2') == ['goto LevelAncientCrypt07']
        assert commands['LevelRedcastle01.on-exit'][2] == {'command': 'goto LevelRedcastle01b', 'condition': "${hero-Sir_Percival-type}=='blackknight'"}
        assert cmds('LevelRedcastle01b.on-exit') == ['remove-items CursedSwordItem 999', 'set-val percival-conversation-portrait chaoscampaign-percival.png', 'upgrade-unit [+Hero]Sir_Percival knight', 'play-conversation CXX_Percival_cleansed', 'goto LevelRedcastle02']
        assert cmds('LevelAlchemistLab01.on-select-1') == ['give-veteran chaoshydra', 'goto LevelAlchemistLab02']
        assert cmds('LevelAlchemistLab01.on-select-2') == ['give-regular stonegolem'] * 4 + ['give-unit-known-type magmagolem', 'give-unit-known-type icegolem', 'give-unit-known-type irongolem', 'unlock-achievement GolemsMasterAchievement', 'goto LevelAlchemistLab02']
        assert cmds('LevelAlchemistLab01.on-select-3') == ['goto LevelAlchemistLab02b']
        assert 'unlock-level LevelSwamps01' in cmds('LevelNitriko02.on-win')
        assert cmds('LevelNitriko02.on-lose')[-1] == 'goto LevelAlchemistLab01'
        assert cmds('LevelTheEnd01.on-select-1') == ['goto-world-map']
        assert cmds('LevelTheEnd01.on-select-2') == ['lock-level *', 'goto LevelTheEnd02']
        assert cmds('LevelTheEnd02.on-exit')[:3] == ['upgrade-unit [+Hero]Sir_Percival paladin', 'remove-unit-attribute Sir_Percival Seduced', 'set-val demon-city-available no']
        assert cmds('LevelTheEnd03.on-win') == ['remove-units [+New]Sir_Percival false', 'remove-units *', 'give-unit marine Den', 'give-unit marine Tom', 'give-unit marine Les', 'goto LevelSecretDulcoSwamps01']
        assert cmds('LevelSecretDulcoSwamps01.on-win') == ['goto LevelTheEnd04']
        assert cmds('LevelSecretDulcoSwamps01.on-lose')[-1] == 'goto LevelTheEnd04'
        assert cmds('LevelTheEnd03.on-lose')[-1] == 'goto LevelTheEnd04'
        assert cmds('LevelTheEnd04.on-select-1') == ['goto LevelQueenOfHell01']
        assert cmds('LevelTheEnd04.on-select-2') == ['goto LevelTheEnd05']
        assert cmds('LevelQueenOfHell07.on-exit') == ['give-unit-attribute BelKara CollarOfCommandItem', 'goto LevelTheEnd06']
        assert commands['LevelTheEnd06.on-exit'][1] == {'command': 'goto LevelTheEnd07', 'condition': "${item-CollarOfCommandItem-count}!='0'"}
        assert cmds('LevelTheEnd06.on-exit')[-1] == 'goto LevelTheEnd06b'
        for level in ['LevelTheEnd06b', 'LevelTheEnd07b']:
            assert cmds(level + '.on-exit') == ['ask-for-review', 'win-game false', 'goto-world-map']
        assert cmds('LevelQueenOfHell06.on-battle-task-1') == ['give-items-direct HellishCandleItem']
        assert cmds('LevelVillage03.on-battle-task-2') == ['give-items-direct StrengthPotionItem GoldBarItem']
        assert translated['chaoscampaign']['LevelVillage03.triggers.on-battle-task-2.text'] == '蛮力药液与金条：在第6回合结束前消灭萨满'
        deadline_keys = []
        for k, task in tasks.items():
            m = re.search(r'\$\{battle-turn-number\}LESS_EQUAL_(\d+)', task.get('condition', ''))
            if m:
                level, trigger = k.split('.', 1)
                assert f'第{m[1]}回合结束前' in translated['chaoscampaign'][level + '.triggers.' + trigger + '.text'], k
                deadline_keys.append(k)
    # The shared Demon City caller lives outside the campaign archive.
    with ZipFile(args.game / 'aof-data.zip') as archive:
        path = 'com/aof/resource/campaign/level/shared/shared-demoncity.xml'
        node = ET.fromstring(archive.read(path))
        city_calls = [{'command': c.text.strip(), 'condition': c.get('condition')} for c in node.findall('.//commands') if c.text and 'CXX_DemonCity_enter' in c.text]
        assert city_calls == [{'command': 'play-conversation CXX_DemonCity_enter', 'condition': "(${campaign-name}=='chaoscampaign')"}]
        explicit.setdefault('CXX_DemonCity_enter', []).append('aof-data.zip/' + path)
    core_refs = {}
    with ZipFile(args.game / 'aof.jar') as archive:
        for path in ['com/aof/component/swing/dialog/SwingItemsCacheDialog$ItemsCachePanel$7.class', 'com/aof/domain/campaign/factory/ConversationsObjectFactory.class']:
            assert b'CXX_BelKara_rose' in archive.read(path)
            core_refs[path] = ['CXX_BelKara_rose']
    linked = set(explicit) | {g for values in boards.values() for g in values} | {'CXX_BelKara_rose'}
    unlinked = sorted(set(groups) - linked)
    assert unlinked == ['C19_Fiend_death', 'CXX_Please_review_us']
    report = {'source_sha256': hashes, 'level_content_entries': 487, 'dialogue_content_entries': 402,
              'total_content_entries': 889, 'level_group_counts': counts, 'dialogue_group_counts': dialogue_counts,
              'text_free_levels': empty, 'excluded_internal_xml_fields': [n + '.text' for n in INTERNAL],
              'source_only_keys': [], 'source_xml_differences': mismatches,
              'image_only_indices': images, 'dialogue_flags': flags,
              'serialized_board_references': boards, 'explicit_dialogue_references': explicit,
              'groups_without_verified_explicit_reference': unlinked, 'shared_campaign_calls': shared_calls,
              'shared_demon_city_calls': city_calls, 'core_class_references': core_refs,
              'choices': choices, 'tasks': tasks, 'inclusive_deadline_keys': deadline_keys,
              'commands': commands, 'trigger_conditions': conditions,
              'limits': ['Source entry coverage excludes script-generated English and does not establish resource loading precedence.',
                         'Serialized names and XML commands do not prove runtime triggering.',
                         'Original invented incantations and creature speech are retained; resource entries are not words.'],
              'installed': False, 'in_game_test': False}
    (ROOT / 'inspection/chaos-complete-xml-validation.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'entries': 889, 'xml_nodes': len(nodes), 'content_level_groups': sum(v > 0 for v in counts.values()), 'dialogue_groups': len(groups), 'boards': len(boards), 'board_name_occurrences': sum(sum(v.values()) for v in boards.values()), 'choices': len(choices), 'tasks': len(tasks), 'inclusive_deadlines': len(deadline_keys), 'images': len(images), 'flags': len(flags), 'unlinked': unlinked, 'external_xml_call_sites': sum(len(v) for v in shared_calls.values())}, ensure_ascii=False))

if __name__ == '__main__':
    main()
