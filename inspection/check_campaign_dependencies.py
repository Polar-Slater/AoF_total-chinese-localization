"""Check declared campaign reaction dependencies against original dialogue and level XML."""
import argparse
from collections import Counter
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


def normalize(value):
    return ''.join(html.unescape(re.sub(r'<[^>]+>', ' ', value)).split())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game', type=Path, required=True)
    args = parser.parse_args()
    with contextlib.redirect_stdout(io.StringIO()):
        build = runpy.run_path(str(ROOT / 'build_translation.py'))
    read = build['read_properties']
    reports = {}
    for campaign, scope in build['campaign_coverage'].items():
        if not scope.get('dependency_references'):
            continue
        stem = campaign + '-conversations'
        source_path = ROOT / 'source' / scope['source_directory'] / (stem + '-en.properties')
        source = read(source_path, 'cp1252')
        translated = read(ROOT / 'translation' / (stem + '-zh.properties'))
        expected = {'CONVERSATIONS', 'LOCALE'}
        groups = scope['conversation_families']
        group_counts = {}
        with ZipFile(args.game / 'data' / (scope['source_directory'] + '.zip')) as archive:
            assert archive.read('com/aof/resource/text/i18n/' + stem + '-en.properties') == source_path.read_bytes(), ('Stale reference', stem)
            for group in groups:
                dialogue = ET.fromstring(archive.read('com/aof/resource/conversation/' + group + '.xml'))
                keys = set()
                for index, conversation in enumerate(dialogue.findall('conversations')):
                    for field in ('name', 'text', 'selection-text'):
                        value = conversation.findtext(field)
                        if value is not None and value.strip():
                            key = f'{group}.conversations.{index}.{field}'
                            assert normalize(value) == normalize(source[key]), ('XML/source mismatch', key)
                            assert key in translated, ('Missing translation', key)
                            keys.add(key)
                assert keys == {k for k in source if k.startswith(group + '.')}, ('Incomplete XML group', group)
                expected.update(keys)
                group_counts[group] = len(keys)
        assert expected == translated.keys(), ('Dependency coverage mismatch', stem)
        references = []
        for reference in scope['dependency_references']:
            with ZipFile(args.game / 'data' / reference['archive']) as archive:
                root = ET.fromstring(archive.read(reference['xml']))
            actual = {}
            for level in root.findall('levels'):
                commands = [c.text.strip() for c in level.findall('.//commands')
                            if c.text and any(g in c.text for g in groups)]
                if not commands:
                    continue
                name = level.get('name')
                assert level.get('type') == 'battle' and name in reference['battle_turns'], ('Unexpected dependency level', name)
                desired = reference['damage_commands'] + [reference['turn_command_prefix'] + str(reference['battle_turns'][name])]
                assert Counter(commands) == Counter(desired), ('Changed dependency commands', name)
                init = [c.text.strip() for c in level.findall("triggers[@type='on-init']/commands") if c.text]
                assert all(command in init for command in commands), ('Dependency no longer initialized on battle entry', name)
                actual[name] = commands
            assert actual.keys() == reference['battle_turns'].keys(), ('Missing dependency battle', reference['archive'])
            references.append({'archive': reference['archive'], 'xml': reference['xml'], 'battle_commands': actual})
        reports[campaign] = {'translated_content_entries': len(translated) - 2,
                             'source_dialogue_content_entries': len(source) - 2,
                             'groups': group_counts, 'references': references,
                             'runtime_trigger_behavior': 'Not tested; static definitions and command references checked.'}
    (ROOT / 'inspection/campaign-dependencies-validation.json').write_text(json.dumps(reports, indent=2) + '\n', encoding='utf-8')
    print('PASS: campaign dependency XML, complete groups and battle commands checked.')


if __name__ == '__main__':
    main()
