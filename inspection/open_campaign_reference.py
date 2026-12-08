"""Derive the missing Sandworm reference from original XML, never from translated text."""
from pathlib import Path
from zipfile import ZipFile
import xml.etree.ElementTree as ET
from inspection.expansion_levels import level_values


def sandworm_values(xml):
    root = ET.fromstring(xml)
    values = level_values(xml, {}, 'owsandwormcampaign')
    values['title'] = root.findtext('title').strip()
    lines = [line.strip() for line in root.findtext('description').strip().splitlines()]
    values['description'] = '<html><body>' + '<br>'.join(lines) + '</body></html>'
    assert len(values) == 14
    return values


def extract_open_reference(game, root):
    with ZipFile(game / 'data/aof-total.zip') as archive:
        assert 'com/aof/resource/text/i18n/owsandwormcampaign-en.properties' not in archive.namelist()
        values = sandworm_values(archive.read('com/aof/resource/campaign/owsandwormcampaign.xml'))
    target = root / 'source/aof-total/derived/owsandwormcampaign-en.properties'
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(('# Derived from original Sandworm XML; not a bundled English resource.\n'
        + ''.join(k + '=' + v + '\n' for k, v in values.items())).encode('cp1252'))
    return target
