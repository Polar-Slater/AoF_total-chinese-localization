"""Audit all sixteen open-campaign resources against archive-separated originals."""
import argparse
import contextlib
import hashlib
import io
import json
from pathlib import Path
import re
import runpy
import sys
import xml.etree.ElementTree as ET
from zipfile import ZipFile
from check_human_complete import extract, normalize

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from inspection.open_campaign_reference import sandworm_values


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game', type=Path, required=True)
    args = parser.parse_args()
    with contextlib.redirect_stdout(io.StringIO()):
        build = runpy.run_path(str(ROOT / 'build_translation.py'))
    read = build['read_properties']
    scopes = {k: v for k, v in build['campaign_coverage'].items() if v.get('campaign_kind') == 'open'}
    assert len(scopes) == 16
    runtime = {k for values in build['runtime_values'].values() for k in values}
    available = {k.split('.conversations.')[0] for k in runtime if '.conversations.' in k}
    reports, differences = {}, {}
    for stem, scope in scopes.items():
        path = ROOT / 'source' / scope['source_directory'] / scope.get('level_reference', stem + '-en.properties')
        source = read(path, 'cp1252')
        zh = read(ROOT / f'translation/{stem}-zh.properties')
        assert source.keys() == zh.keys()
        with ZipFile(args.game / 'data' / scope['xml_archive']) as archive:
            raw = archive.read(f'com/aof/resource/campaign/{stem}.xml')
        if stem == 'owsandwormcampaign':
            assert source == sandworm_values(raw)
            source_kind = 'Derived from current original XML; bundled English properties absent.'
        else:
            with ZipFile(args.game / 'data' / (scope['source_directory'] + '.zip')) as archive:
                assert path.read_bytes() == archive.read('com/aof/resource/text/i18n/' + path.name)
            source_kind = 'Bundled English properties.'
        # Compare every duplicate English resource, rather than assuming archive precedence.
        copies, copy_differences = {}, {}
        for archive_path in sorted((args.game / 'data').glob('*.zip')):
            with ZipFile(archive_path) as archive:
                name = f'com/aof/resource/text/i18n/{stem}-en.properties'
                if name in archive.namelist():
                    data = archive.read(name)
                    values = dict(line.split('=', 1) for line in data.decode('cp1252').splitlines()
                                  if line and not line.startswith('#') and '=' in line)
                    changed = {k: v for k, v in values.items() if source.get(k) != v}
                    assert values.keys() == source.keys()
                    if changed:
                        assert stem == 'owundeadcampaign' and archive_path.name == 'aof-undead.zip'
                        assert changed == {'description': source['description'].replace('<body>', '<body>CHAPTER I<br>', 1)}
                        copy_differences[archive_path.name] = changed
                    copies[archive_path.name] = hashlib.sha256(data).hexdigest()
        if stem == 'owsandwormcampaign':
            assert not copies
        root = ET.fromstring(raw)
        fields = {k: root.findtext(k) for k in ['title', 'description']}
        images, flags, choices, commands, node_types, references = [], [], {}, {}, {}, {}
        for node in root.findall('levels'):
            name = node.get('name')
            node_types[name] = node.get('type')
            fields.update(extract(node, name, images, flags))
            for t in node.findall('triggers'):
                key = name + '.' + t.get('type')
                commands[key] = dict(t.attrib, commands=[dict(command=c.text.strip(), condition=c.get('condition')) for c in t.findall('commands')])
                if t.get('type').startswith('on-select-'):
                    choices[key] = commands[key]
                    assert name + '.triggers.' + t.get('type') + '.text' in zh
                for c in t.findall('commands'):
                    for group in re.findall(r'play-conversation\s+([A-Za-z0-9_]+)', c.text or ''):
                        assert group in available, (stem, group)
                        references.setdefault(group, []).append(key)
        assert source.keys() - {'CAMPAIGN', 'LOCALE'} <= fields.keys()
        excluded = {k: v for k, v in fields.items() if k not in source}
        assert all(k == 'LevelWorldMapEventsFreeWorldCampaign.location.name' and node_types[k.split('.')[0]] == 'hidden' for k in excluded)
        for k in source.keys() - {'CAMPAIGN', 'LOCALE'}:
            if normalize(fields[k]) != normalize(source[k]):
                differences[stem + '.' + k] = {'english_properties': source[k], 'xml': fields[k]}
            assert re.findall(r'<[^>]+>', zh[k]) == re.findall(r'<[^>]+>', source[k]), (stem, k)
        assert not images and not flags
        assert commands['LevelDefeat.on-init']['commands'] == [dict(command='play-conversation SXX_Defeat_difficulty', condition=None)]
        assert commands['LevelDefeat.on-exit']['commands'][-1]['command'] == 'end-game'
        reports[stem] = dict(content_entries=len(zh)-2, source_kind=source_kind,
            xml_archive=scope['xml_archive'], xml_sha256=hashlib.sha256(raw).hexdigest(), source_copies=copies,
            duplicate_source_differences=copy_differences,
            nodes=node_types, choices=choices, triggers=commands, shared_dialogue_references=references,
            excluded_hidden_fields=excluded)
    assert differences == {'owchaoscampaign.LevelStart01.conversations.0.text': {
        'english_properties': 'Welcome to Age of Fear open campaigns!', 'xml': 'Welcome to the open campaigns!'}}
    assert sum(r['content_entries'] for r in reports.values()) == 267
    # The same four globally keyed dialogue entries occur in six archives: emit them once.
    canonical = ROOT / 'source/aof-human/owhumancampaign-conversations-en.properties'
    source = read(canonical, 'cp1252')
    zh = read(ROOT / 'translation/owhumancampaign-conversations-zh.properties')
    assert source.keys() == zh.keys() and len(zh)-2 == 4
    copies = {}
    for archive_path in sorted((args.game / 'data').glob('*.zip')):
        with ZipFile(archive_path) as archive:
            for name in archive.namelist():
                if '/text/i18n/ow' in name and name.endswith('-conversations-en.properties'):
                    data = archive.read(name)
                    assert data == canonical.read_bytes()
                    copies[archive_path.name + ':' + Path(name).name] = hashlib.sha256(data).hexdigest()
    assert len(copies) == 6
    with ZipFile(args.game / 'aof-data.zip') as archive:
        xml = ET.fromstring(archive.read('com/aof/resource/conversation/OXX_Please_review_us.xml'))
    fields = extract(xml, 'OXX_Please_review_us', [], [])
    assert fields.keys() == source.keys() - {'LOCALE', 'CONVERSATIONS'}
    dialogue_differences = {k: dict(english_properties=source[k], xml=v) for k, v in fields.items()
                           if normalize(v) != normalize(source[k])}
    assert set(dialogue_differences) == {'OXX_Please_review_us.conversations.1.text'}
    assert dialogue_differences['OXX_Please_review_us.conversations.1.text']['xml'] == (
        'We are always eager to get feedback, it helps us improve. We would like to ask you to please write a review. Thank you for supporting indie developers!')
    differences.update(dialogue_differences)
    report = dict(date='2026-12-01', campaigns=reports, level_content_entries=267,
        independent_dialogue_content_entries=4, total_content_entries=271,
        dialogue_source_copies=copies, deduplicated_global_dialogue_group='OXX_Please_review_us',
        source_xml_differences=differences, installed=False, in_game_test=False,
        limits=['Shared events and script-generated English are not added to these totals.',
                'Sandworm key derivation is checked separately with the engine key functions; runtime discovery and layout are untested.',
                'Bundled product availability text is preserved; actual ownership gating is not tested.'])
    (ROOT / 'inspection/open-campaigns-validation.json').write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf8')
    print(json.dumps(dict(campaigns=16, content_entries=271, nodes=sum(len(r['nodes']) for r in reports.values()),
        choices=sum(len(r['choices']) for r in reports.values()), excluded_hidden_fields=sum(len(r['excluded_hidden_fields']) for r in reports.values()),
        duplicate_dialogue_sources=6, source_xml_differences=len(differences))))


if __name__ == '__main__':
    main()
