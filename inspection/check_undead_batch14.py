"""Validate the Catacombs battle, outcome and U13 dialogue translation batch."""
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
LEVELS = ['Level49', 'Level50', 'Level51']
GROUPS = ['U13_Necromancer_death']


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
        for name in LEVELS + ['Level49b']:
            level = nodes[name]
            values = {}
            for field in ['text', 'location.name']:
                value = level.findtext(field.replace('.', '/'))
                if value and value.strip():
                    if name == 'Level50' and field == 'text':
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
            'U13_Bloody_Catacombs': {'U13_Necromancer_death': 1},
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
        for name in LEVELS + ['Level49b']:
            for trigger in nodes[name].findall('triggers'):
                commands[name + '.' + trigger.get('type')] = [(c.text.strip(), c.get('condition')) for c in trigger.findall('commands')]
        expected_routes = {
            'Level49.on-exit': [('lock-level *', None), ('give-gold 1000', None), ('goto Level49b', None)],
            'Level49b.on-exit': [('goto Level50', None)],
            'Level50.on-init': [
                ('give-unit-attribute * ConversationOnDeath,UXX_PlayerUnit_death', None),
                ('give-unit-attribute Plague_Zombie ConversationOnDetonate,UXX_PlagueZombie_detonate', None),
                ('give-unit-attribute Krill ConversationOnDamage,UXX_Krill_damage', None),
                ('give-unit-attribute Noea ConversationOnDamage,UXX_Noea_damage', None),
            ],
            'Level50.on-win': [('give-item DemonHeartItem', "${item-DemonHeartItem-count}=='0'"), ('give-unit-experience * 250', None), ('goto Level51', None)],
            'Level50.on-lose': [('goto ${defeat-level-name}', None)],
            'Level50.on-battle-task-1': [('give-item SeerHatItem', None)],
            'Level51.on-exit': [('remove-unit-permanent-wounds *', None), ('unlock-level Level52b', None), ('goto-world-map', None)],
        }
        assert commands == expected_routes, 'Catacombs routes or conditions changed'
        task = nodes['Level50'].find("triggers[@type='on-battle-task-1']")
        condition = "(${battle-enemy-race-Necromancers-count}=='0')AND(${battle-turn-number}LESS_EQUAL_20)"
        assert task.get('condition') == condition
        task_conditions = {'on-battle-task-1': condition}
        assert nodes['Level50'].findtext('board-team') == 'Krill'
        assert nodes['Level50'].findtext('board-file') == 'U13_Bloody_Catacombs.brd'
        assert 'Level52b' in nodes
        assert images == []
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
              'runtime_trigger_behavior': 'Not tested; conditional Demon Heart, task reward, permanent-wound removal, dynamic defeat target and world-map return preserved.'}
    (ROOT / 'inspection/undead-batch14-xml-validation.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print('PASS: 18 content fields, one dialogue group and board reference, rewards, wound removal and linked routes verified.')


if __name__ == '__main__':
    main()
