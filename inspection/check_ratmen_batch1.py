"""Audit the Ratmen campaign opening through the village escape and Sorodon invitation."""
import argparse,contextlib,hashlib,io,json,re,runpy,xml.etree.ElementTree as ET,zlib
from pathlib import Path
from zipfile import ZipFile
from check_human_complete import extract,normalize

ROOT=Path(__file__).resolve().parents[1]
LEVELS='''LevelFrozenLandsRevisitedIntroBattle01a LevelFrozenLandsRevisitedIntroBattle01b
LevelFrozenLandsRevisitedIntroBattle01c LevelFrozenLandsRevisitedIntroBattle01d
LevelFrozenLandsRevisited01 LevelFrozenLandsRevisited02a LevelFrozenLandsRevisited02b
LevelFrozenLandsRevisited02c LevelVillageRaid01 LevelVillageRaid01b LevelVillageRaid01c
LevelVillageRaid02a LevelVillageRaid02b LevelVillageRaid02c LevelDefeat'''.split()
GROUPS='''R00_BlackKnight_damage R00_BlackKnight_death R00_BlackKnight_turn R00_Zombie_death
R01_Footman_damage R01_Footman_panic R02_Indulf_turn R02_Lexa_panic R02_Lexa_turn RXX_Sorodon_intro'''.split()

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game',type=Path,required=True);args=p.parse_args()
    with contextlib.redirect_stdout(io.StringIO()):build=runpy.run_path(str(ROOT/'build_translation.py'))
    read=build['read_properties'];sources={};zh={};hashes={}
    with ZipFile(args.game/'data/aof5-ratmen.zip') as archive:
        for stem in ['ratmencampaign','ratmencampaign-conversations']:
            path=ROOT/f'source/aof5-ratmen/{stem}-en.properties'
            assert path.read_bytes()==archive.read('com/aof/resource/text/i18n/'+path.name)
            hashes[path.name]=hashlib.sha256(path.read_bytes()).hexdigest()
            sources[stem]=read(path,'cp1252');zh[stem]=read(ROOT/f'translation/{stem}-zh.properties')
        root=ET.fromstring(archive.read('com/aof/resource/campaign/ratmencampaign.xml'))
        nodes={n.get('name'):n for n in root.findall('levels')}
        images=[];flags=[];counts={};dialogue_counts={};excluded={};commands={};triggers={};boards={}
        for field in ['title','description']:
            assert normalize(root.findtext(field))==normalize(sources['ratmencampaign'][field])
        for name in LEVELS:
            node=nodes[name];values=extract(node,name,images,flags)
            keys={k for k in sources['ratmencampaign'] if k.startswith(name+'.')}
            assert keys<=values.keys(),name
            excluded.update({k:v for k,v in values.items() if k not in keys})
            for key in keys:
                assert normalize(values[key])==normalize(sources['ratmencampaign'][key]),key
                assert key in zh['ratmencampaign']
                if key.endswith('.location.name'):assert '('+sources['ratmencampaign'][key]+')' in zh['ratmencampaign'][key]
            counts[name]=len(keys)
            for t in node.findall('triggers'):
                key=name+'.'+t.get('type')
                commands[key]=[{'command':c.text.strip(),'condition':c.get('condition')} for c in t.findall('commands')]
                triggers[key]=dict(t.attrib,commands=commands[key])
            board=node.findtext('board-file')
            if board:
                raw=archive.read('com/aof/resource/board/'+board);assert raw.startswith(b'BAT-ZIP-')
                data=zlib.decompress(raw[8:]);assert data.startswith(bytes.fromhex('aced0005'))
                all_groups={k.split('.')[0] for k in sources['ratmencampaign-conversations'] if '.' in k}
                found={g:data.count(b'\x74'+len(g).to_bytes(2,'big')+g.encode()) for g in all_groups}
                boards[board]={g:n for g,n in found.items() if n};assert set(boards[board])<=set(GROUPS)
        assert sum(counts.values())+2==len(zh['ratmencampaign'])-2==241
        for key in excluded:
            assert key.endswith('.text') and nodes[key.split('.')[0]].get('type')=='battle',key
        for group in GROUPS:
            node=ET.fromstring(archive.read('com/aof/resource/conversation/'+group+'.xml'))
            assert not node.findall('.//commands') and not node.findall('.//trigger-ref')
            values=extract(node,group,images,flags)
            assert values.keys()=={k for k in sources['ratmencampaign-conversations'] if k.startswith(group+'.')}
            for key,value in values.items():
                assert normalize(value)==normalize(sources['ratmencampaign-conversations'][key]),key
                assert key in zh['ratmencampaign-conversations']
            dialogue_counts[group]=len(values)
        assert sum(dialogue_counts.values())==len(zh['ratmencampaign-conversations'])-2==64
        available={k.split('.conversations.')[0] for v in build['runtime_values'].values() for k in v if '.conversations.' in k}
        refs={};follow={};dynamic={}
        for key,cmd in commands.items():
            for c in cmd:
                for group in re.findall(r'(?:ConversationOn[A-Za-z]+,|play-conversation\s+)([A-Za-z0-9_]+)',c['command']):
                    assert group in available,(key,group);refs.setdefault(group,[]).append(key)
                for dest in re.findall(r'(?:goto|unlock-level)\s+(Level[A-Za-z0-9_]+)',c['command']):
                    assert dest in nodes,dest
                    if dest not in LEVELS:follow.setdefault(dest,[]).append(key)
                if c['command'].startswith('goto ${'):dynamic.setdefault(key,[]).append(c['command'])
        assert set(GROUPS)==({g for g in refs if g.startswith('R')}|{g for b in boards.values() for g in b})
        def cmds(key):return [c['command'] for c in commands[key]]
        intro='LevelFrozenLandsRevisitedIntroBattle01a'
        assert cmds(intro+'.on-select-1')==['set-val tutorial yes','set-val lexa-conversation-portrait ratmencampaign-lexa-young.png','goto LevelFrozenLandsRevisitedIntroBattle01b']
        skip=cmds(intro+'.on-select-2')
        assert skip[-2:]==['give-gold 1272 true','goto LevelSorodonRatmen01a']
        assert 'give-unit blackknightindulf Indulf true' in skip and 'give-unit witchyoung Lexa true' in skip
        assert 'give-unit-experience-direct Indulf 240' in skip and 'give-unit-experience-direct Lexa 351' in skip
        assert 'give-unit-attribute Lexa InvisibilitySpell' in skip
        for i,game in [(22,'Roulette'),(23,'Cards'),(24,'Dice'),(25,'Cups')]:
            t=triggers[f'{intro}.on-select-{i}'];assert t['condition']=="${debug}=='true'" and t['hidden-when-disabled']=='true'
            assert cmds(f'{intro}.on-select-{i}')==['give-gold 50000 true','set-val return-level-name ${level-name}',f'play-conversation SXX_Game{game}_init_select true']
        for name,target in [('LevelFrozenLandsRevisitedIntroBattle01c','LevelFrozenLandsRevisitedIntroBattle01d'),('LevelVillageRaid01b','LevelVillageRaid01c'),('LevelVillageRaid02b','LevelVillageRaid02c')]:
            assert cmds(name+'.on-win')==cmds(name+'.on-lose')==['goto '+target]
        assert cmds('LevelFrozenLandsRevisitedIntroBattle01d.on-exit')==['give-gold -10000000','goto LevelFrozenLandsRevisited01']
        assert cmds('LevelFrozenLandsRevisited02b.on-init')==['give-unit-attribute * PlotArmor']
        assert cmds('LevelFrozenLandsRevisited02b.on-lose')==['goto ${defeat-level-name}']
        assert 'give-unit-attribute Indulf ConversationOnTurn,R02_Indulf_turn,4' in cmds('LevelVillageRaid01b.on-init')
        assert 'give-unit witchyoung Lexa true' in cmds('LevelVillageRaid01c.on-exit')
        assert 'give-unit-attribute Lexa CraftingIdentify' in cmds('LevelVillageRaid01c.on-exit')
        assert 'give-unit-attribute Lexa GiantSpiderBlackSelfPolymorphSpell' in cmds('LevelVillageRaid01c.on-exit')
        assert 'give-unit-experience-direct Lexa 307' in cmds('LevelVillageRaid01c.on-exit')
        assert cmds('LevelVillageRaid02b.on-init')==['give-unit-attribute Indulf PlotArmor,true','give-unit-attribute Lexa PlotArmor,true','give-unit-attribute Indulf ConversationOnTurn,R02_Lexa_turn,3']
        assert cmds('LevelVillageRaid02c.on-exit')==['remove-units-but-heroes * false','set-val tutorial','remove-unit-attribute * DisableCapture',
            'unlock-level LevelSorodon01','play-conversation RXX_Sorodon_intro','unlock-achievement BurnedVillageAchievement','goto-world-map']
        assert cmds('LevelDefeat.on-init')==['play-conversation SXX_Defeat_difficulty']
        assert cmds('LevelDefeat.on-exit')==['unlock-achievement BattleLostAchievement','end-game']
        assert nodes['LevelDefeat'].findtext('config/save-enabled')!='true'
        choices={k:v for k,v in triggers.items() if '.on-select-' in k};tasks={k:v for k,v in triggers.items() if '.on-battle-task-' in k}
        assert len(choices)==6 and not tasks and len(boards)==4
        scope=build['campaign_coverage']['ratmencampaign']
        assert scope['levels']==LEVELS and scope['conversation_families']==GROUPS
        assert scope['separate_expansion_resources']==['quickfemaleassassindlc','machinewardlc']
        assert len(sources['ratmencampaign'])-2==3036 and len(sources['ratmencampaign-conversations'])-2==1290
        assert sum(k.startswith(('LevelQuickFemaleAssassin','LevelMachineWar')) for k in sources['ratmencampaign'])==616
        report={'source_sha256':hashes,'level_counts':counts,'title_and_description_entries':2,'dialogue_counts':dialogue_counts,
            'commands':commands,'triggers':triggers,'choices':choices,'battle_tasks':tasks,'excluded_internal_fields':excluded,
            'images':images,'flags':flags,'board_dialogue_name_occurrences':boards,'explicit_dialogue_references':refs,
            'follow_up_destinations':follow,'dynamic_exits':dynamic,'source_only_keys_in_scope':[],
            'new_content_entries':305,'source_main_level_entries':2420,'source_dialogue_entries':1290,'separate_expansion_level_entries':616,
            'limits':['Skip-intro destination and later Sorodon levels remain outside this batch.',
                      'Static commands and serialized names do not establish runtime triggers, rewards or layout.',
                      'Shared debug minigames retain their existing shared coverage; script-generated English is separate.'],
            'installed':False,'in_game_test':False}
        (ROOT/'inspection/ratmen-batch1-xml-validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(json.dumps({'entries':305,'levels':len(counts),'groups':len(dialogue_counts),'choices':len(choices),'tasks':len(tasks),
            'boards':boards,'excluded':excluded,'images':images,'flags':flags,'follow_ups':follow},ensure_ascii=False))

if __name__=='__main__':main()
