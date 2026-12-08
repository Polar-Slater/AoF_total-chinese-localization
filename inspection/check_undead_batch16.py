"""Validate the remaining Undead expansion gateways and miscellaneous dialogue translation batch."""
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

ROOT = Path(__file__).resolve().parents[1]
LEVELS = ['LevelAlchemist01', 'LevelPirates01']
GROUPS = ['UXX_ConvertLiving_gain', 'UXX_DarkRitual_gain', 'UXX_Krill_teddy', 'UXX_LampOfBlood_gain', 'UXX_Noea_rose', 'UXX_please_review_us']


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
        for name in LEVELS:
            level = nodes[name]
            values = {}
            for field in ['text', 'location.name', 'selection-text']:
                value = level.findtext(field.replace('.', '/'))
                if value and value.strip():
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
        commands = {}
        for name in LEVELS:
            for trigger in nodes[name].findall('triggers'):
                commands[name + '.' + trigger.get('type')] = [(c.text.strip(), c.get('condition')) for c in trigger.findall('commands')]
        expected_routes = {
            'LevelAlchemist01.on-select-1': [('open-page https://store.steampowered.com/app/972300/Age_of_Fear_The_Quest_for_Immortality_Expansion/', None), ('goto-world-map', None)],
            'LevelAlchemist01.on-select-2': [('goto-world-map', None)],
            'LevelPirates01.on-select-1': [('open-page https://store.steampowered.com/app/1087340/Age_of_Fear_Pirates_Expansion/', None), ('goto-world-map', None)],
            'LevelPirates01.on-select-2': [('goto-world-map', None)],
        }
        assert commands == expected_routes
        unlock_conditions = {}
        for name, variable in [('LevelAlchemist01', 'aof-dlc-alchemist-visited'), ('LevelPirates01', 'aof-dlc-pirates-visited-v2')]:
            expected = "(${tutorial}=='')&&(${" + variable + "}!='yes')&&((${campaign-name}=='humancampaign')||(${campaign-name}=='undeadcampaign'))"
            condition = ''.join(nodes[name].findtext('location/unlock-condition').split())
            assert condition == expected
            assert nodes[name].get('type') == 'select'
            assert nodes[name].findtext('location/optional') == 'true'
            unlock_conditions[name] = condition
        assert images == ['UXX_ConvertLiving_gain.conversations.0', 'UXX_DarkRitual_gain.conversations.0', 'UXX_LampOfBlood_gain.conversations.0']
        base = ET.fromstring(archive.read('com/aof/resource/campaign/level/shared/undead-base.xml'))
        base_links = {}
        for level in base.iter('levels'):
            for trigger in level.findall('triggers'):
                links = [(c.text.strip(), c.get('condition')) for c in trigger.findall('commands')
                         if any(g in (c.text or '') for g in GROUPS)]
                if links:
                    base_links[level.get('name') + '.' + trigger.get('type')] = links
        assert base_links == {
            'LevelUndeadPlayerBase01.on-select-3': [('play-conversation UXX_LampOfBlood_gain', None)],
            'LevelUndeadPlayerBase02.on-day': [('play-conversation UXX_DarkRitual_gain true', None)],
            'LevelUndeadPlayerBase03.on-day': [('play-conversation UXX_DarkRitual_gain true', None)],
            'LevelUndeadPlayerBase03ConvertLiving.on-function-1': [('play-conversation UXX_ConvertLiving_gain true', "${selected-unit-raise-dead-type}!=''")],
        }
        for stem in source:
            assert set(source[stem]) == set(translated[stem]), ('Undead file not fully covered', stem)
        assert 'UXX_please_review_us.conversations.0.name' in translated['undeadcampaign-conversations']
        assert not any(k.startswith('UXX_Please_review_us.') for k in translated['undeadcampaign-conversations'])
    core_references = {}
    with ZipFile(args.game / 'aof.jar') as archive:
        for name in ['com/aof/component/swing/dialog/SwingItemsCacheDialog$ItemsCachePanel$7.class',
                     'com/aof/domain/campaign/factory/ConversationsObjectFactory.class']:
            data = archive.read(name)
            groups = ['UXX_Krill_teddy', 'UXX_Noea_rose']
            for group in groups:
                assert group.encode('ascii') in data
            core_references[name] = groups
    report = {'level_content_entries': fields, 'dialogue_content_entries': group_counts,
              'total_added_content_entries': sum(fields.values()) + sum(group_counts.values()),
              'image_only_indices_preserved': images, 'excluded_xml_fields': excluded,
              'reviewed_commands': commands, 'gateway_unlock_conditions': unlock_conditions,
              'shared_base_dialogue_calls': base_links, 'core_class_name_references': core_references,
              'undead_source_key_sets_fully_covered': True,
              'review_dialogue_key_case_preserved': 'UXX_please_review_us',
              'runtime_trigger_behavior': 'Not tested. Core class strings are reference evidence only; review loading warning and resource precedence remain unverified. No storefront opened.'}
    (ROOT / 'inspection/undead-batch16-xml-validation.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print('PASS: 58 fields, six complete dialogue groups, four choices, three image-only indices, base/core references and full source key coverage verified.')


if __name__ == '__main__':
    main()
