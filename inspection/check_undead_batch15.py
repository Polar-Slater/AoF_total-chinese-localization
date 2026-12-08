"""Validate the final chapter choices, battle, epilogue and U14 dialogue translation batch."""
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
LEVELS = ['Level52b', 'Level53', 'Level54', 'Level55', 'Level56']
GROUPS = ['U14_Fiend_death', 'U14_Fiend_turn', 'U14_UndeadKing_death', 'U14_Vampire_death']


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
        for name in LEVELS + ['Level52c']:
            level = nodes[name]
            values = {}
            for field in ['text', 'location.name', 'selection-text']:
                value = level.findtext(field.replace('.', '/'))
                if value and value.strip():
                    if name == 'Level53' and field == 'text':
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
                for field in ['text', 'description']:
                    if trigger.get(field):
                        values[f'{name}.triggers.{trigger.get("type")}.{field}'] = trigger.get(field)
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
            'U14_Undead_King': {'U14_Fiend_death': 1, 'U14_Fiend_turn': 1, 'U14_UndeadKing_death': 1, 'U14_Vampire_death': 4},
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
        for name in LEVELS + ['Level52c']:
            for trigger in nodes[name].findall('triggers'):
                commands[name + '.' + trigger.get('type')] = [(c.text.strip(), c.get('condition')) for c in trigger.findall('commands')]
        expected_routes = {
            'Level52b.on-select-1': [('goto-world-map', None)],
            'Level52b.on-select-2': [('lock-level *', None), ('goto Level52c', None)],
            'Level52c.on-exit': [('goto Level53', None)],
            'Level53.on-init': [
                ('give-unit-attribute * ConversationOnDeath,UXX_PlayerUnit_death', None),
                ('give-unit-attribute Plague_Zombie ConversationOnDetonate,UXX_PlagueZombie_detonate', None),
                ('give-unit-attribute Krill ConversationOnDamage,UXX_Krill_damage', None),
                ('give-unit-attribute Noea ConversationOnDamage,UXX_Noea_damage', None),
            ],
            'Level53.on-win': [('goto Level54', None)],
            'Level53.on-lose': [('goto ${defeat-level-name}', None)],
            'Level53.on-battle-task-1': [('noop', None)],
            'Level54.on-exit': [('unlock-achievement MarchOfTheDeadAchievement', None), ('upgrade-unit [+Hero]Krill undeadking', None), ('set-val krill-conversation-portrait undeadcampaign-undeadking.png', None), ('goto Level55', None)],
            'Level55.on-exit': [('set-val show-visions-enabled no', None), ('give-unit-attribute Krill UndeadCrownItem', None), ('goto Level56', None)],
            'Level56.on-exit': [('ask-for-review', None), ('win-game false', None), ('goto-world-map', None)],
        }
        assert commands == expected_routes, 'Final chapter routes or conditions changed'
        task = nodes['Level53'].find("triggers[@type='on-battle-task-1']")
        condition = "(${battle-enemy-type-undeadking-count}=='0')"
        assert task.get('condition') == condition
        task_conditions = {'on-battle-task-1': condition}
        assert nodes['Level52b'].get('type') == 'select'
        assert [t.get('type') for t in nodes['Level52b'].findall('triggers')] == ['on-select-1', 'on-select-2']
        assert all(t.get('condition') is None for t in nodes['Level52b'].findall('triggers'))
        assert nodes['Level53'].findtext('board-team') == 'Krill'
        assert nodes['Level53'].findtext('board-file') == 'U14_Undead_King.brd'
        assert images == ['Level55.conversations.0', 'Level56.conversations.0']
        ignore_dead = []
        for group in GROUPS:
            dialogue = ET.fromstring(archive.read('com/aof/resource/conversation/' + group + '.xml'))
            for index, conversation in enumerate(dialogue.findall('conversations')):
                if conversation.findtext('ignore-dead') == 'true':
                    ignore_dead.append(f'{group}.conversations.{index}')
        assert ignore_dead == ['U14_Fiend_turn.conversations.0', 'U14_Fiend_turn.conversations.2', 'U14_Vampire_death.conversations.0']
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
              'ignore_dead_indices_preserved': ignore_dead,
              'runtime_trigger_behavior': 'Not tested; exploration and final-chapter choices, dynamic defeat target, ending commands and ask-for-review preserved.'}
    (ROOT / 'inspection/undead-batch15-xml-validation.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print('PASS: 91 content fields, four dialogue groups, seven board references, two choices and ending commands verified.')


if __name__ == '__main__':
    main()
