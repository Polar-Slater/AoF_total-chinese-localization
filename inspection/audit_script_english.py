"""Inventory script text without changing game or translation resources.

XML commands are parsed structurally. Battle files receive a bounded scan of
Java serialization string tokens, not full deserialization or gameplay tests.
"""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import zipfile
import zlib

ROOT = Path(__file__).resolve().parents[1]
CREATE = {'give-unit', 'give-unit-scaled', 'give-hero', 'give-regular', 'give-veteran', 'give-elite'}
MINIGAMES = {'shared-game-cards.xml', 'shared-game-cups.xml', 'shared-game-roulette.xml'}


def serialized_strings(data):
    """Candidate TC_STRING / TC_LONGSTRING payloads; does not follow references."""
    for match in re.finditer(b'[\x74\x7c]', data):
        start = match.start()
        length_bytes = 2 if data[start] == 0x74 else 8
        end = start + 1 + length_bytes
        if end > len(data):
            continue
        size = int.from_bytes(data[start + 1:end], 'big')
        if not 1 < size <= len(data) - end:
            continue
        raw = data[end:end + size]
        # Only script-bearing candidates are needed; never collect author metadata.
        if b'${' not in raw and not raw.startswith((b'SetVariable', b'set-val ', b'change-unit-name ')):
            continue
        try:
            value = raw.decode('utf-8')
        except UnicodeDecodeError:
            continue
        if any(ord(c) < 32 and c not in '\r\n\t' for c in value):
            continue
        yield value


def command_nodes(node, context=''):
    if node.tag in {'campaign', 'levels', 'triggers'} and (node.get('name') or node.get('type')):
        context += '/' + (node.get('name') or node.get('type'))
    if node.tag == 'commands' and node.text and node.text.strip():
        yield context, node.text.strip()
    for child in node:
        yield from command_nodes(child, context)


def classify(variable, value, filename):
    if not value:
        return 'clear_variable'
    if filename in MINIGAMES and (variable == 'game-cups-result' or variable.endswith('-label')
            or '-card-label-' in variable or variable.startswith('game-roulette-select-numbers-')):
        # Roulette variables also hold numbers, not all assignments are patched labels.
        if not value.startswith('${random}') and not re.fullmatch(r'\d+', value):
            return 'installed_minigame_display_scope'
    if variable.startswith('puzzle-lock-'):
        return 'functional_puzzle_letters_or_state'
    if value in {'yes', 'no', 'true', 'false', 'win', 'draw', 'lose', '=ST='}:
        return 'internal_flag_or_format_marker'
    if value.endswith('.png'):
        return 'portrait_resource_identifier'
    if value.startswith('Level') and re.fullmatch(r'[A-Za-z0-9_]+', value):
        return 'level_routing_identifier'
    if re.fullmatch(r'\$\{\[[^]]+\]\}', value):
        return 'existing_localization_lookup'
    if re.fullmatch(r'\$\{[^}]+\}', value):
        return 'variable_passthrough'
    if variable == 'game-cards-player-hand-rank-card' and value == "String(${game-cards-player-hand-rank}).split(',')[0]":
        return 'numeric_rank_extraction'
    if re.fullmatch(r'-?\d+(\.\d+)?', value):
        return 'numeric_value'
    stripped = re.sub(r'\$\{[^}]+\}', '0', value)
    stripped = stripped.replace('parseInt', '').replace('String', '')
    if not re.search('[A-Za-z]', stripped):
        return 'numeric_expression'
    return 'needs_review'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game', type=Path, required=True)
    args = parser.parse_args()
    archives = [args.game / 'aof.jar', args.game / 'aof-data.zip', *sorted((args.game / 'data').glob('*.zip'))]
    references = defaultdict(set)
    for p in sorted((ROOT / 'translation').glob('*.properties')):
        for line in p.read_text(encoding='utf-8').splitlines():
            if line.startswith(('#', '!')) or '=' not in line:
                continue
            key = line.split('=', 1)[0]
            for variable in re.findall(r'\$\{([^}]+)\}', line):
                references[variable].add(p.name + ':' + key)
    archive_counts = []
    commands = []
    boards = []
    other_xml_scripts = []
    patches = json.loads((ROOT / 'translation/minigame-script-patches.json').read_text(encoding='utf-8'))
    source_hashes = {f['source']: f['sha256'] for f in patches['files']}
    for archive in archives:
        count = Counter(xml_files=0, battle_files=0, xml_commands=0)
        with zipfile.ZipFile(archive) as bundle:
            for name in sorted(bundle.namelist()):
                if name.startswith('com/aof/') and name.endswith('.xml'):
                    count['xml_files'] += 1
                    raw = bundle.read(name)
                    if archive.name == 'aof-data.zip' and Path(name).name in source_hashes:
                        if hashlib.sha256(raw).hexdigest() != source_hashes[Path(name).name]:
                            raise ValueError('Installed minigame patch source version needs review: ' + name)
                    node = ET.fromstring(raw)
                    for context, command in command_nodes(node):
                        commands.append(dict(archive=archive.name, resource=name, context=context, command=command))
                        count['xml_commands'] += 1
                    for element in node.iter():
                        if element.tag == 'commands':
                            continue
                        for value in [element.text or '', *element.attrib.values()]:
                            if 'SetVariable' in value or 'set-val ' in value:
                                other_xml_scripts.append(dict(archive=archive.name, resource=name, value=value.strip()))
                if name.endswith('.brd'):
                    count['battle_files'] += 1
                    data = bundle.read(name)
                    if data.startswith(b'BAT-ZIP-'):
                        data = zlib.decompress(data[8:])
                    if not data.startswith(bytes.fromhex('aced0005')):
                        raise ValueError(f'Unrecognized battle format: {archive.name}/{name}')
                    for value in serialized_strings(data):
                        boards.append(dict(archive=archive.name, resource=name, value=value))
        archive_counts.append(dict(archive=archive.name, **count))

    assignments = []
    names = defaultdict(list)
    command_types = Counter()
    for row in commands:
        parts = row['command'].split()
        command_types[parts[0]] += 1
        if parts[0] == 'set-val':
            _, variable, *values = row['command'].split(None, 2)
            value = values[0] if values else ''
            assignments.append(dict(**row, variable=variable, value=value,
                                    classification=classify(variable, value, Path(row['resource']).name)))
        if parts[0] in CREATE and len(parts) > 2 and parts[2] != '*' and '${' not in parts[2]:
            names[parts[2]].append(dict(archive=row['archive'], resource=row['resource'], context=row['context'],
                                       command_type=parts[0], unit_type=parts[1]))
        if parts[0] == 'change-unit-name':
            names[parts[2]].append(dict(archive=row['archive'], resource=row['resource'], context=row['context'],
                                       command_type=parts[0], previous_name=parts[1]))
    inventory = []
    for name, sources in sorted(names.items()):
        identity_refs = [dict(archive=r['archive'], resource=r['resource'], context=r['context'], command_type=r['command'].split()[0])
                         for r in commands if name in r['command'].split()[1:]
                         and r['command'].split()[0] not in CREATE | {'change-unit-name'}]
        inventory.append(dict(source_name=name, display_spelling=name.replace('_', ' '), assignments=sources,
                              other_exact_operand_references=identity_refs))
    classified = Counter(r['classification'] for r in assignments)
    review = [r for r in assignments if r['classification'] == 'needs_review']
    if review:
        raise ValueError('Unclassified assignments: ' + json.dumps(review, ensure_ascii=False))
    board_values = Counter(r['value'] for r in boards)
    report = {
        'date': '2026-12-01', 'game_version': '11.0.5', 'scope': 'XML script audit plus battle serialized-string candidate scan',
        'archives': archive_counts, 'archive_count': len(archives),
        'xml_files': sum(a['xml_files'] for a in archive_counts),
        'battle_files_scanned': sum(a['battle_files'] for a in archive_counts),
        'xml_command_occurrences': len(commands), 'xml_command_types': dict(sorted(command_types.items())),
        'set_val_occurrences': len(assignments), 'set_val_variables': len({r['variable'] for r in assignments}),
        'set_val_classifications': dict(sorted(classified.items())), 'unclassified_set_val': review,
        'minigame_sources_match_registered_patch_hashes': True,
        'localization_lookups': sorted({r['value'] for r in assignments if r['classification'] == 'existing_localization_lookup'}),
        'functional_puzzle_variables': sorted({r['variable'] for r in assignments if r['classification'] == 'functional_puzzle_letters_or_state'}),
        'non_command_xml_script_attributes': other_xml_scripts,
        'battle_script_candidate_strings': sum(board_values.values()),
        'battle_script_candidate_unique_values': dict(sorted(board_values.items())),
        'named_unit_assignment_occurrences': sum(len(n['assignments']) for n in inventory),
        'distinct_scripted_unit_name_values': len(inventory), 'scripted_unit_names': inventory,
        'engine_generated_name_placeholders': {v: len(keys) for v, keys in sorted(references.items())
            if re.fullmatch(r'hero-\d+-name|selected-unit-name', v)},
        'findings': {
            'new_non_name_display_literal_gap_in_xml_set_val': 0,
            'scripted_unit_names': 'English names are passed to GameObject.setName; also used in identity matching. Do not blindly translate operands.',
            'minigame_labels': 'Covered by installed minigame batch 1; not new missing translations',
            'puzzle_letters': 'Functional Latin password alphabet; intentionally retained',
            'dice': 'Numeric rolls/totals and internal result flags; no new display English found',
            'fishing': 'Existing SHARED_GAMEFISHING_STATUS_* localization keys already translated'},
        'limits': ['Counts are archive occurrences, not unique active runtime paths or words',
                   'Battle scan examines string candidates without full object deserialization or following references',
                   'Board-only custom names, generated random names, Java UI literals and image text not exhaustively audited',
                   'Reachability, mod precedence and in-game rendering not tested'],
        'translation_or_runtime_files_changed': False, 'installed_mod_changed': False,
    }
    destination = ROOT / 'inspection/script-english-audit.json'
    destination.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({k: report[k] for k in ['archive_count', 'xml_files', 'battle_files_scanned', 'xml_command_occurrences',
        'set_val_occurrences', 'set_val_variables', 'set_val_classifications', 'named_unit_assignment_occurrences',
        'distinct_scripted_unit_name_values', 'battle_script_candidate_strings']}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
