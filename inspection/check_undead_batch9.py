"""Validate the Bloody Revenge and its related battle dialogue translation batch."""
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
LEVELS = ['Level30', 'Level31', 'Level32']
GROUPS = ['U09_Footman_activation', 'U09_Paladin_death']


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
        for name in LEVELS + ['Level30b']:
            level = nodes[name]
            values = {}
            for field in ['text', 'location.name']:
                value = level.findtext(field.replace('.', '/'))
                if value and value.strip():
                    if name == 'Level31' and field == 'text':
                        assert f'{name}.{field}' not in source['undeadcampaign']
                        excluded.append('Level31.text: internal battle summary absent from English properties')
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
        board = archive.read('com/aof/resource/board/U09_Bloody_Revenge.brd')
        assert board.startswith(b'BAT-ZIP-')
        payload = zlib.decompress(board[8:])
        assert payload.startswith(bytes.fromhex('aced0005'))
        for group in GROUPS[:2]:
            encoded = group.encode('ascii')
            assert b'\x74' + len(encoded).to_bytes(2, 'big') + encoded in payload, ('Missing serialized board name', group)
        commands = {}
        for name in LEVELS + ['Level30b']:
            for trigger in nodes[name].findall('triggers'):
                commands[name + '.' + trigger.get('type')] = [(c.text.strip(), c.get('condition')) for c in trigger.findall('commands')]
        expected_routes = {
            'Level30.on-exit': [('lock-level *', None), ('give-gold 750', None), ('goto Level30b', None)],
            'Level30b.on-exit': [('goto Level31', None)],
            'Level31.on-init': [
                ('give-unit-attribute * ConversationOnDeath,UXX_PlayerUnit_death', None),
                ('give-unit-attribute Krill ConversationOnTurn,UXX_Krill_impatient,24', None),
                ('give-unit-attribute Plague_Zombie ConversationOnDetonate,UXX_PlagueZombie_detonate', None),
                ('give-unit-attribute Krill ConversationOnDamage,UXX_Krill_damage', None),
                ('give-unit-attribute Noea ConversationOnDamage,UXX_Noea_damage', None),
            ],
            'Level31.on-win': [('give-unit-experience * 100', None), ('goto Level32', None)],
            'Level31.on-lose': [('goto ${defeat-level-name}', None)],
            'Level31.on-battle-task-1': [('give-item MagicRegenerationPotionItem', None)],
            'Level32.on-exit': [('goto-world-map', None)],
        }
        assert commands == expected_routes, 'Bloody Revenge routes or conditions changed'
        task = nodes['Level31'].find("triggers[@type='on-battle-task-1']")
        assert task.get('condition') == "(${battle-over}=='true')AND(${battle-turn-number}LESS_EQUAL_12)"
        assert nodes['Level31'].findtext('board-team') == 'Krill'
        assert images == ['Level31.conversations.0']
        board_counts = {}
        for group in GROUPS:
            encoded = group.encode('ascii')
            board_counts[group] = payload.count(b'\x74' + len(encoded).to_bytes(2, 'big') + encoded)
        assert board_counts == {'U09_Footman_activation': 2, 'U09_Paladin_death': 1}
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
              'reviewed_commands': commands, 'runtime_trigger_behavior': 'Not tested; dynamic defeat target preserved.'}
    (ROOT / 'inspection/undead-batch9-xml-validation.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print('PASS: 24 content fields, two dialogue groups, one image-only index, board references, reward and linked routes verified.')


if __name__ == '__main__':
    main()
