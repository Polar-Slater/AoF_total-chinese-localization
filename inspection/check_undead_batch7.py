"""Validate the Greenskins Dispute and linked survival battle translation batch."""
import argparse
import contextlib
import html
import io
import json
from pathlib import Path
import re
import runpy
import xml.etree.ElementTree as ET
import zlib
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
LEVELS = ['Level22', 'Level23', 'LevelSecret01', 'LevelSecret02', 'LevelSecret03']
GROUPS = ['U07_Chieftain_damage', 'U07_OgreOrShaman_death', 'U07_Ogre_damage', 'UXX_Vision_2']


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
    with ZipFile(args.game / 'data/aof-undead.zip') as archive:
        for stem in ['undeadcampaign', 'undeadcampaign-conversations']:
            path = ROOT / f'source/aof-undead/{stem}-en.properties'
            assert archive.read('com/aof/resource/text/i18n/' + path.name) == path.read_bytes(), ('Stale English reference', stem)
            source[stem] = read(path, 'cp1252')
            translated[stem] = read(ROOT / f'translation/{stem}-zh.properties')
        campaign = ET.fromstring(archive.read('com/aof/resource/campaign/undeadcampaign.xml'))
        nodes = {level.get('name'): level for level in campaign.findall('levels')}
        fields = {}
        excluded = []
        for name in LEVELS + ['Level22b']:
            level = nodes[name]
            values = {}
            for field in ['text', 'location.name']:
                value = level.findtext(field.replace('.', '/'))
                if value and value.strip():
                    if name in ['Level23', 'LevelSecret02'] and field == 'text':
                        assert f'{name}.{field}' not in source['undeadcampaign']
                        excluded.append(name + '.text: internal battle summary absent from English properties')
                    else:
                        values[f'{name}.{field}'] = value
            for index, conversation in enumerate(level.findall('conversations')):
                for field in ['name', 'text', 'selection-text']:
                    value = conversation.findtext(field)
                    if value and value.strip():
                        values[f'{name}.conversations.{index}.{field}'] = value
            for trigger in level.findall('triggers'):
                if trigger.get('text'):
                    values[f'{name}.triggers.{trigger.get("type")}.text'] = trigger.get('text')
            assert set(values) == {k for k in source['undeadcampaign'] if k.startswith(name + '.')}, ('Incomplete level', name)
            for key, value in values.items():
                assert normalize(value) == normalize(source['undeadcampaign'][key]), ('XML/source mismatch', key)
                assert key in translated['undeadcampaign'], ('Untranslated field', key)
            fields[name] = len(values)
        images, group_counts = [], {}
        for group in GROUPS:
            dialogue = ET.fromstring(archive.read('com/aof/resource/conversation/' + group + '.xml'))
            keys = set()
            assert not dialogue.findall('.//commands'), ('Unexpected dialogue commands', group)
            for index, conversation in enumerate(dialogue.findall('conversations')):
                if conversation.find('event-file-name') is not None and not conversation.findtext('text'):
                    images.append(f'{group}.conversations.{index}')
                for field in ['name', 'text', 'selection-text']:
                    value = conversation.findtext(field)
                    if value and value.strip():
                        key = f'{group}.conversations.{index}.{field}'
                        assert normalize(value) == normalize(source['undeadcampaign-conversations'][key]), ('XML/source mismatch', key)
                        assert key in translated['undeadcampaign-conversations']
                        keys.add(key)
            assert keys == {k for k in source['undeadcampaign-conversations'] if k.startswith(group + '.')}
            group_counts[group] = len(keys)
        board_references = {}
        for board_name in ['U07_Greenskins_Dispute.brd', 'U15S_Battle_Royale.brd']:
            board = archive.read('com/aof/resource/board/' + board_name)
            assert board.startswith(b'BAT-ZIP-')
            payload = zlib.decompress(board[8:])
            assert payload.startswith(bytes.fromhex('aced0005'))
            found = []
            for group in GROUPS:
                encoded = group.encode('ascii')
                if b'\x74' + len(encoded).to_bytes(2, 'big') + encoded in payload:
                    found.append(group)
            board_references[board_name] = found
        assert board_references == {'U07_Greenskins_Dispute.brd': GROUPS[1:3], 'U15S_Battle_Royale.brd': []}
        # A definition without a literal trigger reference is not proof of a dead dialogue.
        for filename in archive.namelist():
            if filename.endswith(('.xml', '.brd')):
                raw = archive.read(filename)
                if raw.startswith(b'BAT-ZIP-'):
                    raw = zlib.decompress(raw[8:])
                assert b'U07_Chieftain_damage' not in raw, ('New trigger reference; review unlinked status', filename)
        commands = {}
        for name in LEVELS + ['Level22b']:
            for trigger in nodes[name].findall('triggers'):
                commands[name + '.' + trigger.get('type')] = [(c.text.strip(), c.get('condition')) for c in trigger.findall('commands')]
        expected_routes = {
            'Level22.on-exit': [('lock-level *', None), ('give-gold 500', None), ('goto Level22b', None)],
            'Level22b.on-exit': [('goto Level23', None)],
            'Level23.on-win': [('give-unit-experience * 100', None), ('play-conversation UXX_Vision_2', "${show-visions-enabled}=='yes'"), ('goto-world-map', None)],
            'Level23.on-lose': [('goto LevelSecret01', None)],
            'LevelSecret01.on-exit': [('add-units-cache A * true', None), ('remove-units-but-heroes *', None), ('goto LevelSecret02', None)],
            'LevelSecret02.on-win': [('clear-units-cache EXTRA', None), ('remove-units-but-heroes [-New]* false', None), ('retrieve-units-cache A', None), ('clear-units-cache A', None), ('give-unit-experience * 175', None), ('goto LevelSecret03', None)],
            'LevelSecret02.on-lose': [('goto ${defeat-level-name}', None)],
            'LevelSecret03.on-exit': [('goto-world-map', None)],
        }
        for route, expected in expected_routes.items():
            assert commands[route] == expected, ('Changed route', route)
        for name, turn in [('Level23', 22), ('LevelSecret02', 28)]:
            assert commands[name + '.on-init'] == [
                ('give-unit-attribute * ConversationOnDeath,UXX_PlayerUnit_death', None),
                (f'give-unit-attribute Krill ConversationOnTurn,UXX_Krill_impatient,{turn}', None),
                ('give-unit-attribute Plague_Zombie ConversationOnDetonate,UXX_PlagueZombie_detonate', None),
                ('give-unit-attribute Krill ConversationOnDamage,UXX_Krill_damage', None),
                ('give-unit-attribute Noea ConversationOnDamage,UXX_Noea_damage', None),
            ]
        assert nodes['LevelSecret02'].findtext('deploy-turn') == 'false'
        expected_tasks = [
            ('on-battle-task-1', "(${battle-enemy-type-chieftain-count}=='0')AND(${battle-turn-number}LESS_EQUAL_6)", 'give-item BoneArmorItem'),
            ('on-battle-task-2', "(${battle-enemy-type-ogre-count}=='0')AND(${battle-turn-number}LESS_EQUAL_8)", 'give-item BoneHelmetItem'),
        ]
        for event, condition, reward in expected_tasks:
            trigger = nodes['Level23'].find(f"triggers[@type='{event}']")
            assert trigger.get('condition') == condition
            assert commands['Level23.' + event] == [(reward, None)]
        explicit = sorted({group for entries in commands.values() for command, _ in entries
                           for group in re.findall(r'\b(?:UXX|SXX)_[A-Za-z0-9_]+', command)})
        for group in explicit:
            stem = 'shared-conversations-zh.properties' if group.startswith('SXX') else 'undeadcampaign-conversations-zh.properties'
            values = build['runtime_values'][stem]
            assert any(k.startswith(group + '.') for k in values), ('Untranslated dependency', group)
    report = {'level_content_entries': fields, 'dialogue_content_entries': group_counts,
              'total_added_content_entries': sum(fields.values()) + sum(group_counts.values()),
              'image_only_indices_preserved': images, 'excluded_xml_fields': excluded,
              'serialized_board_references_checked': board_references, 'unlinked_dialogue_groups': {'U07_Chieftain_damage': 'XML and English exist; no literal reference in Undead archive XML or decompressed boards'}, 'explicit_dialogue_dependencies': explicit,
              'reviewed_commands': commands, 'runtime_trigger_behavior': 'Not tested; dynamic defeat target preserved.'}
    (ROOT / 'inspection/undead-batch7-xml-validation.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print('PASS: 60 content fields, four dialogue groups, board references, rewards and linked routes verified.')


if __name__ == '__main__':
    main()
