"""Audit Ratmen King's ransom mission and all directly linked dialogue."""
import argparse, contextlib, hashlib, io, json, re, runpy, zlib
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile
from check_human_complete import extract, normalize

ROOT = Path(__file__).resolve().parents[1]
LEVELS = ['LevelDarkCastleKingsRansom01a', 'LevelDarkCastleKingsRansom01b', 'LevelDarkCastleKingsRansom01c', 'LevelDarkCastleKingsRansom01d', 'LevelDarkCastleKingsRansom01e', 'LevelDarkCastleKingsRansom01f', 'LevelDarkCastleKingsRansom01g']
GROUPS = ['R17_EarthElemental_damage', 'R17_EarthElemental_death', 'R17_Indulf_turn', 'R17_Paladin_damage', 'R17_Paladin_death', 'RXX_Indulf_damage2', 'RXX_Indulf_impatient', 'RXX_Indulf_story2', 'RXX_Lexa_damage2']
EXISTING_GROUPS = {'RXX_Indulf_damage2','RXX_Indulf_impatient','RXX_Lexa_damage2'}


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
        assert sum(counts.values()) == 72 and len(excluded) == 2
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
        assert sum(n for g, n in dialogues.items() if g not in EXISTING_GROUPS) == 38
        assert images == ['LevelDarkCastleKingsRansom01e.conversations.6','RXX_Indulf_story2.conversations.2'] and not flags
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
        p = 'LevelDarkCastleKingsRansom01'
        assert cmds(p + 'a.on-exit') == ['unlock-level ' + p + 'b','goto LevelDarkCastle02']
        assert cmds(p + 'b.on-exit') == ['lock-level *','goto ' + p + 'c']
        for source,dest in [('c.on-win','d'),('d.on-exit','e'),('e.on-exit','f'),('f.on-win','g')]:
            assert cmds(p + source) == ['goto ' + p + dest]
        for battle in ['c','f']:
            assert cmds(p + battle + '.on-lose') == ['goto ${defeat-level-name}']
            assert cmds(p + battle + '.on-init')[:2] == [
                'give-unit-attribute Indulf ConversationOnDamage,RXX_Indulf_damage2,3',
                'give-unit-attribute Lexa ConversationOnDamage,RXX_Lexa_damage2']
        assert cmds(p + 'c.on-init')[2:] == ['give-unit-attribute Indulf ConversationOnTurn,R17_Indulf_turn,4']
        assert cmds(p + 'f.on-init')[2:] == ['give-unit-attribute Indulf ConversationOnTurn,RXX_Indulf_impatient,20']
        tasks = {k:v for k,v in triggers.items() if '.on-battle-task-' in k}
        expected = {
            'c.on-battle-task-1': ("(${battle-enemy-race-Priests-count}=='0')AND(${battle-turn-number}LESS_EQUAL_8)",
                'give-items-direct MagicResistancePotionItem','抗魔滴剂：在第8回合结束前杀死所有祭司'),
            'c.on-battle-task-2': ("(${battle-enemy-type-mage-count}=='0')AND(${battle-turn-number}LESS_EQUAL_6)",
                'give-items-direct MagicCrystalItem','魔法水晶：在第6回合结束前消灭法师'),
            'f.on-battle-task-1': ("(${battle-over}=='true')AND(${battle-turn-number}LESS_EQUAL_8)",
                'give-items-direct FlameSwordItem','烈焰之剑：在第8回合结束前赢得战斗'),
            'f.on-battle-task-2': ("(${battle-over}=='true')AND(${battle-ally-dead-count}=='0')",
                'give-items-direct TemplarKnightShieldItem','圣殿骑士之盾：不损失任何单位')}
        assert len(tasks) == 4
        for suffix,(condition,command,text) in expected.items():
            key=p+suffix
            assert tasks[key]['condition']==condition and cmds(key)==[command]
            level,trigger=key.split('.')
            assert zh['ratmencampaign'][level+'.triggers.'+trigger+'.text']==text
        assert cmds(p + 'g.on-exit') == ['give-gold 2000',
            'set-val ratmen-campaign-darkcastle-missions-counter (parseInt(${ratmen-campaign-darkcastle-missions-counter})||0)+1',
            'play-conversation RXX_Indulf_story2','unlock-achievement BlackheartCrestAchievement','goto-world-map']
        assert not any('.on-select-' in k for k in triggers)
        assert boards == {
            'R17_Mountain_Road_I.brd': {'R17_Paladin_damage':1,'R17_Paladin_death':1},
            'R17_Mountain_Road_II.brd': {'R17_EarthElemental_damage':3,'R17_EarthElemental_death':2}}
        data=zlib.decompress(archive.read('com/aof/resource/board/R17_Mountain_Road_II.brd')[8:])
        quake_class='com.aof.domain.attribute.EarthQuakeGlobal'
        assert quake_class.encode() in data
        scope=build['campaign_coverage']['ratmencampaign']
        assert set(LEVELS)<=set(scope['levels']) and set(GROUPS)<=set(scope['conversation_families'])
        assert scope['separate_expansion_resources']==['quickfemaleassassindlc','machinewardlc']
        assert len(zh['ratmencampaign'])-2==1578 and len(zh['ratmencampaign-conversations'])-2==537
        assert set(follow)=={'LevelDarkCastle02'}
        predecessor='LevelDarkCastle02'
        trigger=next(t for t in nodes[predecessor].findall('triggers') if t.get('type')=='on-select-23')
        assert [c.text.strip() for c in trigger.findall('commands')]==['goto '+p+'a']
        assert trigger.get('executions-limit')=='1'
        report=dict(source_sha256=hashes,level_counts=counts,dialogue_counts=dialogues,
            existing_dialogue_groups_rechecked=sorted(EXISTING_GROUPS),commands=commands,triggers=triggers,
            battle_tasks=tasks,excluded_internal_fields=excluded,images=images,flags=flags,
            board_dialogue_name_occurrences=boards,explicit_dialogue_references=refs,
            earthquake_class_present=quake_class,follow_up_destinations=follow,dynamic_failure_exits=dynamic,
            predecessor_unlock=predecessor,new_content_entries=110,translated_main_campaign_entries=2115,
            source_main_campaign_entries=3710,separate_expansion_level_entries=616,installed=False,in_game_test=False,
            limits=['Timed tasks include turns eight, six and eight; Priests is a race selector and mage is a type selector.',
                    'The Flame Sword label says win, while the trigger tests battle-over and turn number without an explicit winner test; defeat handling is untested.',
                    'The successful battle route leads to a failed-kidnapping narrative and fixed 2000-gold payment, not a ransom choice.',
                    'EarthQuakeGlobal is present on the second board; the stated termination timing is retained from source text, not established by this scan.',
                    'Static commands and serialized names do not establish runtime rewards, dialogue order or layout.'])
        (ROOT/'inspection/ratmen-batch9-xml-validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
        print(json.dumps(dict(new_entries=110,nodes=7,new_dialogue_groups=6,dialogue_groups_checked=9,
            tasks=4,inclusive_deadlines=3,boards=2,serialized_names=7,image_only_indices=2,status='PASS')))


if __name__ == '__main__':
    main()
