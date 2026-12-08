"""Validate the Frozen Land battle, outcome and linked dialogue translation batch."""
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
LEVELS = ['Level45', 'Level46', 'Level47']
GROUPS = ['U12_SkeletonRider_damage', 'UXX_Vision_5']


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
        level_images = []
        for name in LEVELS + ['Level45b']:
            level = nodes[name]
            values = {}
            for field in ['text', 'location.name']:
                value = level.findtext(field.replace('.', '/'))
                if value and value.strip():
                    if name == 'Level46' and field == 'text':
                        assert f'{name}.{field}' not in source['undeadcampaign']
                        excluded.append(f'{name}.text: internal battle summary absent from English properties')
                    else:
                        values[f'{name}.{field}'] = value
            for index, conversation in enumerate(level.findall('conversations')):
                if conversation.find('event-file-name') is not None and not conversation.findtext('text'):
                    level_images.append(f'{name}.conversations.{index}')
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
        images, group_counts = level_images.copy(), {}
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
        board_counts = {}
        for board_name, expected in {
            'U12_Frozen_Land': {'U12_SkeletonRider_damage': 3},
        }.items():
            board = archive.read('com/aof/resource/board/' + board_name + '.brd')
            assert board.startswith(b'BAT-ZIP-')
            payload = zlib.decompress(board[8:])
            assert payload.startswith(bytes.fromhex('aced0005'))
            counts = {}
            for group in GROUPS:
                encoded = group.encode('ascii')
                count = payload.count(b'\x74' + len(encoded).to_bytes(2, 'big') + encoded)
                if count:
                    counts[group] = count
            assert counts == expected, ('Board references changed', board_name, counts)
            board_counts[board_name] = counts
        commands = {}
        for name in LEVELS + ['Level45b']:
            for trigger in nodes[name].findall('triggers'):
                commands[name + '.' + trigger.get('type')] = [(c.text.strip(), c.get('condition')) for c in trigger.findall('commands')]
        expected_routes = {
            'Level45.on-exit': [('lock-level *', None), ('give-gold 500', None), ('goto Level45b', None)],
            'Level45b.on-exit': [('goto Level46', None)],
            'Level46.on-init': [
                ('set-val battle-u12-capture-counter', None),
                ('give-unit-attribute * ConversationOnDeath,UXX_PlayerUnit_death', None),
                ('give-unit-attribute Krill ConversationOnTurn,UXX_Krill_impatient,24', None),
                ('give-unit-attribute Plague_Zombie ConversationOnDetonate,UXX_PlagueZombie_detonate', None),
                ('give-unit-attribute Krill ConversationOnDamage,UXX_Krill_damage', None),
                ('give-unit-attribute Noea ConversationOnDamage,UXX_Noea_damage', None),
            ],
            'Level46.on-win': [('give-unit-experience * 150', None), ('goto Level47', None)],
            'Level46.on-lose': [('goto ${defeat-level-name}', None)],
            'Level46.on-battle-task-1': [('give-item DarkElvesStaffItem', None)],
            'Level46.on-battle-task-2': [('give-item MagicImmunityPotionItem 2', None)],
            'Level47.on-exit': [('unlock-level Level49', None), ('play-conversation UXX_Vision_5', "${show-visions-enabled}=='yes'"), ('goto-world-map', None)],
        }
        assert commands == expected_routes, 'Frozen Land routes or conditions changed'
        task_conditions = {}
        for number, condition in [
            (1, "(${battle-u12-capture-counter}GREATER_EQUAL_8)"),
            (2, "(${battle-over}=='true')AND(${battle-turn-number}LESS_EQUAL_20)"),
        ]:
            task = nodes['Level46'].find(f"triggers[@type='on-battle-task-{number}']")
            assert task.get('condition') == condition
            task_conditions[task.get('type')] = condition
        assert nodes['Level46'].findtext('board-team') == 'Krill'
        assert nodes['Level46'].findtext('board-file') == 'U12_Frozen_Land.brd'
        assert images == ['UXX_Vision_5.conversations.0']
        assert 'Level49' in nodes
        counter_strings = {}
        for value, expected in [('battle-u12-capture-counter', 29), ('(parseInt(${battle-u12-capture-counter})||0)+1', 29), ('SetVariableOnControl', 1)]:
            encoded = value.encode('ascii')
            count = payload.count(b'\x74' + len(encoded).to_bytes(2, 'big') + encoded)
            assert count == expected, ('Capture counter board string changed', value, count)
            counter_strings[value] = count
        explicit = sorted({group for entries in commands.values() for command, _ in entries
                           for group in re.findall(r'\b(?:UXX|SXX)_[A-Za-z0-9_]+', command)})
        for group in explicit:
            stem = 'shared-conversations-zh.properties' if group.startswith('SXX') else 'undeadcampaign-conversations-zh.properties'
            values = build['runtime_values'][stem]
            assert any(k.startswith(group + '.') for k in values), ('Untranslated dependency', group)
    report = {'level_content_entries': fields, 'dialogue_content_entries': group_counts,
              'total_added_content_entries': sum(fields.values()) + sum(group_counts.values()),
              'image_only_indices_preserved': images, 'excluded_xml_fields': excluded,
              'serialized_board_reference_counts': board_counts, 'explicit_dialogue_dependencies': explicit,
              'reviewed_commands': commands, 'reviewed_task_conditions': task_conditions,
              'capture_counter_serialized_strings': counter_strings,
              'runtime_trigger_behavior': 'Not tested; capture-counter strings are static evidence only. Rewards, dynamic defeat target, conditional vision and world-map return preserved.'}
    (ROOT / 'inspection/undead-batch13-xml-validation.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print('PASS: 35 content fields, two dialogue groups, three board references, capture counter, rewards and conditional vision verified.')


if __name__ == '__main__':
    main()
