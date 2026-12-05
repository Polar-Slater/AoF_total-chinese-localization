"""Reproduce the isolated name-identity probe and current-dialogue candidates.

No game/mod/save files are written. The display prototype is not installed.
"""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re
import subprocess
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game', type=Path, required=True)
    args = parser.parse_args()
    audit = json.loads((ROOT / 'inspection/script-english-audit.json').read_text(encoding='utf-8'))
    names = audit['scripted_unit_names']
    if len(names) != 70:
        raise ValueError('Review changed name scope before running the 70-name probe')
    wanted = {n['display_spelling']: n['source_name'] for n in names}
    chinese = {}
    for p in sorted((ROOT / 'pilot-mod/com/aof/resource/text/i18n').glob('*-zh.properties')):
        values = dict(line.split('=', 1) for line in p.read_text(encoding='ascii').splitlines()
                      if '=' in line and not line.startswith(('#', '!')))
        if 'CONVERSATIONS' not in values:
            continue
        for key, value in values.items():
            chinese[key] = re.sub(r'\\u([a-fA-F0-9]{4})', lambda m: chr(int(m[1], 16)), value)
    candidates = defaultdict(list)
    archives = [args.game / 'aof.jar', args.game / 'aof-data.zip', *sorted((args.game / 'data').glob('*.zip'))]
    for archive in archives:
        with zipfile.ZipFile(archive) as bundle:
            for name in sorted(bundle.namelist()):
                if '/conversation/' not in name or not name.endswith('.xml'):
                    continue
                node = ET.fromstring(bundle.read(name))
                for i, conversation in enumerate(node.findall('conversations')):
                    original = (conversation.findtext('name') or '').strip()
                    key = f'{Path(name).stem}.conversations.{i}.name'
                    if original in wanted and key in chinese:
                        candidates[wanted[original]].append(dict(chinese=chinese[key], key=key,
                                                                 archive=archive.name, resource=name))
    entries = []
    for row in names:
        sources = candidates[row['source_name']]
        variants = sorted({s['chinese'] for s in sources})
        entries.append(dict(source_name=row['source_name'], display_spelling=row['display_spelling'],
                            current_dialogue_candidates=variants,
                            status='existing_dialogue_candidate' if len(variants) == 1 else
                                   'review_multiple_candidates' if variants else 'needs_context_review',
                            examples=sources[:3], production_mapping=False))
    catalog = dict(date='2026-12-01', basis='Current independent dialogue XML speaker fields joined to current Chinese runtime keys; not obsolete English properties',
                   candidate_only=True, not_loaded_by_build=True, entries=entries)
    (ROOT / 'inspection/scripted-name-localization-candidates.json').write_text(
        json.dumps(catalog, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    local = ROOT / 'backups/display-name-investigation-20261201'
    local.mkdir(parents=True, exist_ok=True)
    fixture = local / 'audited-names.txt'
    fixture.write_text(''.join(n['source_name'] + '\n' for n in names), encoding='utf-8')
    java = args.game / 'jre/windows64/bin/java.exe'
    result = subprocess.run([str(java), '-Djava.awt.headless=true', '-cp', str(args.game / 'aof.jar'),
                             str(ROOT / 'inspection/CheckScriptedDisplayNames.java'), str(fixture)],
                            capture_output=True, encoding='utf-8')
    (local / 'probe.log').write_text(result.stdout + result.stderr, encoding='utf-8')
    if result.returncode:
        raise RuntimeError('Name probe failed; inspect the local probe.log')
    if result.stdout.count('PASS:') != 6 or 'LIMIT:' not in result.stdout:
        raise ValueError('Unexpected name-probe output')
    report = {
        'date': '2026-12-01', 'game_version': '11.0.5',
        'game_jar_sha256': hashlib.sha256((args.game / 'aof.jar').read_bytes()).hexdigest(),
        'investigated_names': 70,
        'normal_name_only_matches_verified': 70,
        'matches_broken_by_direct_chinese_rename': 70,
        'matches_broken_by_bilingual_stored_name': 70,
        'display_only_prototype_identity_preservation_cases': 70,
        'unchanged_in_memory_serialized_object_cases': 70,
        'object_serialization_round_trips': 70,
        'actual_rename_commands_checked': ['Edward -> Sir Edward', 'Nazell -> Zellan'],
        'prototype_locales': ['zh', 'en', 'de (raw-name fallback)'],
        'player_renamable_and_unknown_names_preserved_in_probe': True,
        'normal_type_i18n_is_not_custom_name_alias': True,
        'candidate_status_counts': dict(Counter(e['status'] for e in entries)),
        'supported_workshop_display_alias_hook_found': False,
        'prototype_installed_or_connected_to_game_ui': False,
        'production_name_translation_implemented': False,
        'recommendation': 'Add an engine-supported presentation-only name lookup; retain raw getName identity and save values. Do not replace stored names or globally change getName.',
        'integration_surfaces': ['unit HUD and information panels', 'recruitment and inventory lists',
                                 'combat messages and other player-visible logs', 'text-only hero/selected-unit substitutions'],
        'limits': ['Synthetic labels test separation, not the quality of 70 Chinese name translations',
                   'Neutral probe type/race isolates name matching; actual selectors may also match type, race or id',
                   'Object serialization is not a complete campaign save/load test',
                   'Prototype requires production campaign/type scoping and explicit player-rename provenance',
                   'No supported hook found in inspected engine paths and modding guide; not a proof that no extension is possible',
                   'No full in-game rendering, resource discovery or multi-mod test'],
        'runtime_or_translation_changed': False, 'installed_mod_changed': False,
        'steam_uploaded': False, 'github_pushed': False,
    }
    (ROOT / 'inspection/scripted-display-name-investigation.json').write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(result.stdout)
    print('Current-dialogue candidate status:', report['candidate_status_counts'])


if __name__ == '__main__':
    main()
