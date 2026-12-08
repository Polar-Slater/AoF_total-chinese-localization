"""Validate the Chaos opening and both escape routes against installed game resources."""
import argparse
import contextlib
import html
import io
import json
from pathlib import Path
import re
import runpy
import xml.etree.ElementTree as ET
from zipfile import ZipFile
import zlib

ROOT = Path(__file__).resolve().parents[1]
LEVELS = ['LevelArena01', 'LevelArena02', 'LevelArena03', 'LevelArena04',
          'LevelTower01', 'LevelTower02', 'LevelTunnels01', 'LevelTunnels02',
          'LevelTunnels03', 'LevelPortal02', 'LevelPortal03',
          'LevelHumanRealm01', 'LevelHumanRealm02', 'LevelDefeat']
GROUPS = ['C01_Yagon_damaged', 'C01_Yagon_death', 'C02_Slime_damage',
          'C03_Berserker_damage', 'C03_Demonologist_damage']
INTERNAL = {n + '.text' for n in ['LevelArena03', 'LevelTower02', 'LevelTunnels02', 'LevelPortal02']}

def normalize(value):
    return ''.join(html.unescape(re.sub(r'<[^>]+>', ' ', value)).split())

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game', type=Path, required=True)
    args = parser.parse_args()
    with contextlib.redirect_stdout(io.StringIO()):
        build = runpy.run_path(str(ROOT / 'build_translation.py'))
    read = build['read_properties']
    source, translated = {}, {}
    with ZipFile(args.game / 'data/aof2-chaos.zip') as archive:
        for stem in ['chaoscampaign', 'chaoscampaign-conversations']:
            path = ROOT / f'source/aof2-chaos/{stem}-en.properties'
            assert path.read_bytes() == archive.read('com/aof/resource/text/i18n/' + path.name), ('Stale source', stem)
            source[stem] = read(path, 'cp1252')
            translated[stem] = read(ROOT / f'translation/{stem}-zh.properties')
        campaign = ET.fromstring(archive.read('com/aof/resource/campaign/chaoscampaign.xml'))
        nodes = {n.get('name'): n for n in campaign.findall('levels')}
        assert campaign.findtext('start-level') == 'LevelArena01'
        for key in ['title', 'description']:
            assert normalize(campaign.findtext(key)) == normalize(source['chaoscampaign'][key])
        counts, commands, exclusions, choices, images = {}, {}, [], {}, []
        for name in LEVELS:
            node, fields = nodes[name], {}
            for field in ['text', 'location.name', 'selection-text']:
                value = node.findtext(field.replace('.', '/'))
                if value and value.strip():
                    key = name + '.' + field
                    if key in INTERNAL:
                        assert key not in source['chaoscampaign']
                        exclusions.append(key)
                    else:
                        fields[key] = value
            for index, conversation in enumerate(node.findall('conversations')):
                if conversation.find('event-file-name') is not None and not conversation.findtext('text'):
                    images.append(f'{name}.conversations.{index}')
                for field in ['name', 'text', 'selection-text']:
                    value = conversation.findtext(field)
                    if value and value.strip():
                        fields[f'{name}.conversations.{index}.{field}'] = value
            for trigger in node.findall('triggers'):
                key = name + '.' + trigger.get('type')
                commands[key] = [c.text.strip() for c in trigger.findall('commands')]
                assert trigger.get('condition') is None, ('Unexpected condition', key)
                assert all(c.get('condition') is None for c in trigger.findall('commands'))
                for field in ['text', 'description']:
                    if trigger.get(field):
                        fields[f'{name}.triggers.{trigger.get("type")}.{field}'] = trigger.get(field)
                if trigger.get('type').startswith('on-select-'):
                    choices[key] = commands[key]
            expected = {k for k in source['chaoscampaign'] if k.startswith(name + '.')}
            assert set(fields) == expected, ('Level fields', name, set(fields) ^ expected)
            for key, value in fields.items():
                assert normalize(value) == normalize(source['chaoscampaign'][key]), ('Source/XML mismatch', key)
                assert key in translated['chaoscampaign']
            counts[name] = len(expected)
        assert set(exclusions) == INTERNAL and not images
        dialogue_counts = {}
        for group in GROUPS:
            dialogue = ET.fromstring(archive.read('com/aof/resource/conversation/' + group + '.xml'))
            assert not dialogue.findall('.//commands')
            fields = {}
            for index, conversation in enumerate(dialogue.findall('conversations')):
                assert conversation.find('event-file-name') is None
                for field in ['name', 'text', 'selection-text']:
                    value = conversation.findtext(field)
                    if value and value.strip():
                        fields[f'{group}.conversations.{index}.{field}'] = value
            assert set(fields) == {k for k in source['chaoscampaign-conversations'] if k.startswith(group + '.')}
            for key, value in fields.items():
                assert normalize(value) == normalize(source['chaoscampaign-conversations'][key]), key
                assert key in translated['chaoscampaign-conversations']
            dialogue_counts[group] = len(fields)
        expected_boards = {
            'C01_Hellish_Arena': {'C01_Yagon_damaged': 1, 'C01_Yagon_death': 1},
            'C02_Underworld_Tunnels': {'C02_Slime_damage': 2},
            'C03_Portal_I': {'C03_Demonologist_damage': 1}, 'C03_Portal_II': {}}
        all_groups = {k.split('.conversations.')[0] for k in source['chaoscampaign-conversations'] if '.conversations.' in k}
        for board, expected in expected_boards.items():
            raw = archive.read('com/aof/resource/board/' + board + '.brd')
            assert raw.startswith(b'BAT-ZIP-')
            data = zlib.decompress(raw[8:])
            assert data.startswith(bytes.fromhex('aced0005'))
            found = {g: data.count(b'\x74' + len(g).to_bytes(2, 'big') + g.encode('ascii')) for g in all_groups}
            assert {g: count for g, count in found.items() if count} == expected
        routes = {
            'LevelArena02.on-exit': ['goto LevelArena03'],
            'LevelArena03.on-win': ["remove-units [+New]Xar'Yagon false", 'remove-units-but-heroes *', 'give-unit-experience * 25', 'goto LevelArena04'],
            'LevelTower01.on-exit': ['goto LevelTower02'],
            'LevelTower02.on-win': ['give-unit-attribute BelKara RingOfMagicItem', 'give-unit-experience * 100', 'goto LevelPortal03'],
            'LevelTunnels01.on-exit': ['goto LevelTunnels02'],
            'LevelTunnels02.on-win': ['give-unit-experience * 25', 'goto LevelTunnels03'],
            'LevelTunnels03.on-exit': ['goto LevelPortal02'],
            'LevelPortal02.on-init': ['give-unit-attribute Berserker ConversationOnDamage,C03_Berserker_damage'],
            'LevelPortal02.on-win': ['give-unit-experience * 25', 'goto LevelPortal03'],
            'LevelPortal03.on-exit': ['unlock-achievement FromHellWithLoveAchievement', 'give-unit-experience * 50', 'remove-units-but-heroes *', 'unlock-level LevelHumanRealm01', 'goto-world-map'],
            'LevelHumanRealm01.on-exit': ['lock-level *', 'give-gold 1500 true', 'goto LevelHumanRealm02'],
            'LevelHumanRealm02.on-exit': ['give-unit-attribute BelKara TribalNecklaceItem true', 'unlock-level LevelKnightPercival01', 'goto-world-map'],
            'LevelDefeat.on-init': ['play-conversation SXX_Defeat_difficulty'],
            'LevelDefeat.on-exit': ['unlock-achievement BattleLostAchievement', 'end-game']}
        for name in ['LevelArena03', 'LevelTower02', 'LevelTunnels02', 'LevelPortal02']:
            routes[name + '.on-lose'] = ['goto ${defeat-level-name}']
        for key, expected in routes.items():
            assert commands[key] == expected, ('Route changed', key)
        assert len(commands) == len(routes) + 4
        common = ['set-val tutorial yes', "give-unit succubus Bel'Kara true", 'give-unit-attribute BelKara Hero,1',
                  'give-unit-attribute BelKara SeductionSpell', 'give-unit-attribute BelKara Unbreakable', 'give-unit-attribute BelKara FireStarter']
        assert commands['LevelArena01.on-select-1'] == common + [
            'give-unit-attribute BelKara DisableCapture', 'give-veteran berserker Carato true',
            'remove-unit-attribute Carato Berserker', 'give-unit-attribute Carato CampaignBonusMaxHitPoints,3',
            'give-unit-attribute Carato ChaosCorrupted', 'give-veteran berserker Turwick true',
            'remove-unit-attribute Turwick Berserker', 'give-unit-attribute Turwick CampaignBonusMaxHitPoints,3',
            'give-unit-attribute Turwick ChaosChosen', 'goto LevelArena02']
        assert commands['LevelArena01.on-select-2'] == common + ['give-unit-experience-direct * 357', 'unlock-level LevelHumanRealm01', 'goto-world-map']
        prefix = ['remove-units-but-heroes *', 'give-unit-attribute BelKara NestingDollItem']
        suffix = ['give-regular chaosspawngreater', 'give-regular chaosspawngreater', 'give-veteran imp', 'give-veteran imp']
        assert commands['LevelArena04.on-select-1'] == prefix + ['give-regular chaosspawngreater', 'give-regular berserker', 'give-regular berserker'] + suffix + ['goto LevelTunnels01']
        assert commands['LevelArena04.on-select-2'] == prefix + ['give-regular berserker', 'give-regular chaosspawngreater', 'give-regular berserker'] + suffix + ['goto LevelTower01']
        shared_source = read(ROOT / 'source/aof-data/shared-conversations-en.properties', 'cp1252')
        shared_zh = read(ROOT / 'pilot-mod/com/aof/resource/text/i18n/shared-conversations-zh.properties', 'ascii')
        shared_keys = {k for k in shared_source if k.startswith('SXX_Defeat_difficulty.')}
        assert shared_keys and shared_keys <= shared_zh.keys()
        assert 'LevelKnightPercival01' in nodes
    report = {
        'level_content_entries': counts, 'title_and_description_entries': 2,
        'dialogue_content_entries': dialogue_counts, 'new_content_entries': sum(counts.values()) + 2 + sum(dialogue_counts.values()),
        'source_content_entries': sum(len(v) - 2 for v in source.values()),
        'excluded_internal_fields': sorted(exclusions), 'choices': choices,
        'checked_commands': commands, 'board_dialogue_name_occurrences': expected_boards,
        'shared_defeat_dependency_keys': len(shared_keys),
        'defeat_destination': 'Dynamic ${defeat-level-name}; LevelDefeat translated, runtime destination unverified',
        'original_spell_retained': ['LevelArena02.text (embedded incantation)', 'LevelArena03.conversations.1.text'],
        'installed': False, 'in_game_test': False}
    (ROOT / 'inspection/chaos-batch1-xml-validation.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('PASS: 14 level groups, 5 dialogue groups, 4 choices, 4 boards; 83/889 content entries.')

if __name__ == '__main__':
    main()
