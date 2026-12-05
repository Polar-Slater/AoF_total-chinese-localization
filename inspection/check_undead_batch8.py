"""Validate the Last Stand and its linked awakening sequence translation batch."""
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
LEVELS = ['Level24', 'Level26', 'Level27', 'Level28']
GROUPS = ['U08_Krill_death', 'U08_SirLucan_damage', 'UXX_Vision_3']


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
        for name in LEVELS + ['Level25']:
            level = nodes[name]
            values = {}
            for field in ['text', 'location.name']:
                value = level.findtext(field.replace('.', '/'))
                if value and value.strip():
                    if name == 'Level26' and field == 'text':
                        assert f'{name}.{field}' not in source['undeadcampaign']
                        excluded.append('Level26.text: internal battle summary absent from English properties')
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
        board = archive.read('com/aof/resource/board/U08_Last_Stand.brd')
        assert board.startswith(b'BAT-ZIP-')
        payload = zlib.decompress(board[8:])
        assert payload.startswith(bytes.fromhex('aced0005'))
        for group in GROUPS[:2]:
            encoded = group.encode('ascii')
            assert b'\x74' + len(encoded).to_bytes(2, 'big') + encoded in payload, ('Missing serialized board name', group)
        commands = {}
        for name in LEVELS + ['Level25']:
            for trigger in nodes[name].findall('triggers'):
                commands[name + '.' + trigger.get('type')] = [(c.text.strip(), c.get('condition')) for c in trigger.findall('commands')]
        expected_routes = {
            'Level24.on-exit': [('lock-level *', None), ('goto Level26', None)],
            'Level25.on-exit': [('goto Level26', None)],
            'Level26.on-win': [('upgrade-unit [+Hero]Krill lich', None), ('set-val krill-conversation-portrait undeadcampaign-krill-lich.png', None), ('goto Level27', None)],
            'Level26.on-lose': [('upgrade-unit [+Hero]Krill lich', None), ('set-val krill-conversation-portrait undeadcampaign-krill-lich.png', None), ('goto Level27', None)],
            'Level27.on-exit': [('lock-level *', None), ('ask-for-review', None), ('goto Level28', None)],
            'Level28.on-exit': [('unlock-level Level30', None), ('unlock-level Level33', None), ('play-conversation UXX_Vision_3', "${show-visions-enabled}=='yes'"), ('goto-world-map', None)],
        }
        assert commands == expected_routes, 'Last Stand routes or conditions changed'
        assert nodes['Level26'].findtext('board-team') == 'Observer'
        assert nodes['Level26'].findtext('save-game-disabled') == 'true'
        assert not nodes['Level26'].findall("triggers[@type='on-battle-task-1']")
        assert images == ['Level27.conversations.0', 'UXX_Vision_3.conversations.0']
        # Level25 is defined, but the active route from Level24 bypasses it.
        incoming_shop_commands = [c.text.strip() for c in campaign.findall('.//commands')
                                  if c.text and c.text.strip() == 'goto Level25']
        assert not incoming_shop_commands, 'New shop link requires review'
        explicit = sorted({group for entries in commands.values() for command, _ in entries
                           for group in re.findall(r'\b(?:UXX|SXX)_[A-Za-z0-9_]+', command)})
        for group in explicit:
            stem = 'shared-conversations-zh.properties' if group.startswith('SXX') else 'undeadcampaign-conversations-zh.properties'
            values = build['runtime_values'][stem]
            assert any(k.startswith(group + '.') for k in values), ('Untranslated dependency', group)
    report = {'level_content_entries': fields, 'dialogue_content_entries': group_counts,
              'total_added_content_entries': sum(fields.values()) + sum(group_counts.values()),
              'image_only_indices_preserved': images, 'excluded_xml_fields': excluded,
              'serialized_board_references_checked': GROUPS[:2], 'explicit_dialogue_dependencies': explicit,
              'reviewed_commands': commands, 'runtime_trigger_behavior': 'Not tested; observer battle and identical win/loss routes preserved.'}
    (ROOT / 'inspection/undead-batch8-xml-validation.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print('PASS: 28 content fields, three dialogue groups, two image-only indices, board references and linked routes verified.')


if __name__ == '__main__':
    main()
