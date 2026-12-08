"""Audit complete Human campaign resources, original XML, choices and dialogue dependencies."""
import argparse
import contextlib
import hashlib
import io
import json
from pathlib import Path
import re
import runpy
import xml.etree.ElementTree as ET
import zlib
from zipfile import ZipFile
from check_human_batch2 import normalize

ROOT = Path(__file__).resolve().parents[1]
INTERNAL_LEVELS = ['Level00', 'Level04', 'Level06', 'Level10', 'Level16', 'Level20', 'Level24',
                   'Level27', 'Level28a', 'Level32', 'Level37', 'Level41', 'Level48', 'Level50',
                   'Level54', 'Level57a', 'Level58', 'Level60', 'LevelSecret02', 'LevelSecret03']
SOURCE_ONLY = {'Level04.triggers.on-battle-task-2.text'}


def extract(node, prefix, images, flags):
    fields = {}
    for field in ['text', 'location.name', 'selection-text']:
        value = node.findtext(field.replace('.', '/'))
        if value and value.strip():
            fields[prefix + '.' + field] = value
    for i, conversation in enumerate(node.findall('conversations')):
        if conversation.find('event-file-name') is not None and not conversation.findtext('text'):
            images.append(f'{prefix}.conversations.{i}')
        for flag in ['ignore-focus', 'ignore-dead']:
            if conversation.findtext(flag) == 'true':
                flags.append(f'{prefix}.conversations.{i}.{flag}')
        for field in ['name', 'text', 'selection-text']:
            value = conversation.findtext(field)
            if value and value.strip():
                fields[f'{prefix}.conversations.{i}.{field}'] = value
    for trigger in node.findall('triggers'):
        for field in ['text', 'description']:
            if trigger.get(field):
                fields[f'{prefix}.triggers.{trigger.get("type")}.{field}'] = trigger.get(field)
    return fields


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game', type=Path, required=True)
    args = parser.parse_args()
    with contextlib.redirect_stdout(io.StringIO()):
        build = runpy.run_path(str(ROOT / 'build_translation.py'))
    read = build['read_properties']
    sources, translated = {}, {}
    with ZipFile(args.game / 'data/aof-human.zip') as archive:
        reference_hashes = {}
        for stem in ['humancampaign', 'humancampaign-conversations']:
            path = ROOT / f'source/aof-human/{stem}-en.properties'
            assert path.read_bytes() == archive.read('com/aof/resource/text/i18n/' + path.name), ('Stale source', stem)
            reference_hashes[path.name] = hashlib.sha256(path.read_bytes()).hexdigest()
            sources[stem] = read(path, 'cp1252')
            translated[stem] = read(ROOT / f'translation/{stem}-zh.properties')
            assert sources[stem].keys() == translated[stem].keys(), ('Missing or extra keys', stem)
        root = ET.fromstring(archive.read('com/aof/resource/campaign/humancampaign.xml'))
        nodes = {n.get('name'): n for n in root.findall('levels')}
        images, flags, level_counts, empty_levels = [], [], {}, []
        fields = {k: root.findtext(k) for k in ['title', 'description']}
        commands, conditions, choices, tasks = {}, {}, {}, {}
        for name, node in nodes.items():
            level_fields = extract(node, name, images, flags)
            fields.update(level_fields)
            level_counts[name] = len(set(level_fields) & sources['humancampaign'].keys())
            if level_counts[name] == 0:
                assert node.get('type') == 'shop', ('Unexpected text-free level', name)
                empty_levels.append(name)
            for t in node.findall('triggers'):
                key = name + '.' + t.get('type')
                commands[key] = [{'command': c.text.strip(), 'condition': c.get('condition')}
                                 for c in t.findall('commands')]
                if t.get('condition'):
                    conditions[key] = t.get('condition')
                if t.get('type').startswith('on-select-'):
                    choices[key] = {**t.attrib, 'commands': commands[key]}
                if t.get('type').startswith('on-battle-task-'):
                    tasks[key] = {**t.attrib, 'commands': commands[key]}
        excluded = {name + '.text' for name in INTERNAL_LEVELS}
        assert fields.keys() - sources['humancampaign'].keys() == excluded
        assert sources['humancampaign'].keys() - fields.keys() - {'LOCALE', 'CAMPAIGN'} == SOURCE_ONLY
        for key in fields.keys() & sources['humancampaign'].keys():
            assert normalize(fields[key]) == normalize(sources['humancampaign'][key]), ('Source/XML mismatch', key)
        for name in INTERNAL_LEVELS:
            assert nodes[name].get('type') == 'battle'
        groups = list(dict.fromkeys(k.split('.')[0] for k in sources['humancampaign-conversations'] if '.' in k))
        dialogue_counts = {}
        for group in groups:
            node = ET.fromstring(archive.read('com/aof/resource/conversation/' + group + '.xml'))
            assert not node.findall('.//commands'), ('New dialogue script requires review', group)
            values = extract(node, group, images, flags)
            expected = {k for k in sources['humancampaign-conversations'] if k.startswith(group + '.')}
            assert values.keys() == expected, ('Dialogue field coverage', group)
            for key, value in values.items():
                assert normalize(value) == normalize(sources['humancampaign-conversations'][key]), key
            dialogue_counts[group] = len(values)
        assert sum(dialogue_counts.values()) == 386
        assert len(sources['humancampaign']) - 2 == 456
        # Exact original location spelling is retained even where the English story varies.
        for key, value in sources['humancampaign'].items():
            if key.endswith('.location.name'):
                assert '(' + value + ')' in translated['humancampaign'][key], key
        for place in ['Silverhill', 'Oldriver', 'Coldspell', 'Highcastle', 'Silverbush', 'Janistown']:
            assert '(' + place + ')' in translated['humancampaign']['Level62.text'], place
        boards = {}
        for node in nodes.values():
            board = node.findtext('board-file')
            if not board or board in boards:
                continue
            raw = archive.read('com/aof/resource/board/' + board)
            assert raw.startswith(b'BAT-ZIP-')
            payload = zlib.decompress(raw[8:])
            assert payload.startswith(bytes.fromhex('aced0005'))
            found = {}
            for group in groups:
                encoded = group.encode('ascii')
                count = payload.count(b'\x74' + len(encoded).to_bytes(2, 'big') + encoded)
                if count:
                    found[group] = count
            boards[board] = found
        # Include Human-base callers without modifying or counting the shared resource again.
        base = ET.fromstring(archive.read('com/aof/resource/campaign/level/shared/human-base.xml'))
        base_calls = {}
        for node in base.iter('levels'):
            for trigger in node.findall('triggers'):
                values = [c.text.strip() for c in trigger.findall('commands') if c.text]
                if any('HXX_' in c for c in values):
                    base_calls[node.get('name') + '.' + trigger.get('type')] = values
        for tier in [2, 3]:
            assert 'give-gold 200 true' in base_calls[f'LevelHumanPlayerBase0{tier}.on-day']
            assert 'give-unit-attribute [-Undead][-Demon][-Elemental][-MagicImmunity]* Blessed' in base_calls[f'LevelHumanPlayerBase0{tier}.on-select-5']
        all_translated_groups = {k.split('.conversations.')[0] for values in build['runtime_values'].values()
                                 for k in values if '.conversations.' in k}
        explicit_refs = {}
        for origin, entries in commands.items():
            for entry in entries:
                for group in re.findall(r'(?:ConversationOn[A-Za-z]+,|play-conversation\s+)([A-Za-z0-9_]+)', entry['command']):
                    assert group in all_translated_groups, ('Untranslated dependency', origin, group)
                    explicit_refs.setdefault(group, []).append(origin)
        for origin, entries in base_calls.items():
            for command in entries:
                for group in re.findall(r'play-conversation\s+(HXX_[A-Za-z0-9_]+)', command):
                    assert group in all_translated_groups
                    explicit_refs.setdefault(group, []).append(origin)
        # Critical branching and ending semantics are fixed independently of text extraction.
        def cmds(key):
            return [c['command'] for c in commands[key]]
        assert cmds('Level33.on-select-1') == ['give-item CursedSwordItem', 'goto-world-map']
        assert cmds('Level33.on-select-2') == ['goto-world-map']
        assert cmds('Level57.on-select-1') == ['goto-world-map']
        assert cmds('Level57.on-select-2') == ['lock-level *', 'goto Level57a']
        for level, destination in [('Level27', 'Level28'), ('Level28a', 'Level29a'), ('Level57a', 'Level57b')]:
            assert commands[level + '.on-win'] == commands[level + '.on-lose']
            assert any(destination in c for c in cmds(level + '.on-win'))
        assert cmds('Level55.on-exit') == ['upgrade-unit [+Hero]Sir_Edward paladin', 'set-val demon-city-available no',
            'set-val edward-conversation-portrait humancampaign-edward.png',
            'set-val edward-night-conversation-portrait humancampaign-edward-night.png',
            'give-elite paladin Sir_Lucan', 'unlock-level Level57', 'goto-world-map']
        assert cmds('Level60.on-win') == ['goto Level61']
        assert cmds('Level61.on-exit') == ['goto Level62']
        assert cmds('Level62.on-exit') == ['unlock-achievement SaviorOfTheKingdomAchievement', 'goto Level63a']
        assert cmds('Level63a.on-exit') == ['goto Level63b']
        assert cmds('Level63b.on-exit') == ['ask-for-review', 'win-game false', 'goto-world-map']
        deadline_keys = []
        for key, task in tasks.items():
            match = re.search(r'\$\{battle-turn-number\}LESS_EQUAL_(\d+)', task.get('condition', ''))
            if match:
                level, trigger = key.split('.', 1)
                assert f'第{match[1]}回合结束前' in translated['humancampaign'][level + '.triggers.' + trigger + '.text'], key
                deadline_keys.append(key)
        linked = set(explicit_refs) | {g for refs in boards.values() for g in refs}
        unlinked = sorted(set(groups) - linked)
        assert unlinked == ['HXX_Please_review_us'], ('Unexpected unverified groups', unlinked)
    report = {'source_sha256': reference_hashes, 'level_content_entries': 456, 'dialogue_content_entries': 386,
              'total_content_entries': 842, 'level_group_counts': level_counts, 'dialogue_group_counts': dialogue_counts,
              'text_free_shop_levels': empty_levels, 'excluded_internal_xml_fields': sorted(excluded),
              'source_only_keys': sorted(SOURCE_ONLY), 'image_only_indices_preserved': images,
              'dialogue_flags_preserved': flags, 'serialized_board_references': boards,
              'explicit_dialogue_references': explicit_refs, 'groups_without_verified_explicit_reference': unlinked,
              'reviewed_choices': choices, 'reviewed_tasks': tasks, 'inclusive_deadline_keys': deadline_keys,
              'level_commands': commands, 'trigger_conditions': conditions, 'shared_base_calls': base_calls,
              'limits': ['Full source coverage does not include script-generated English or whole-game coverage.',
                        'Source-only Level04 treasure task remains unverified (RES-006).',
                        'Review dialogue exists with uppercase P; ask-for-review calls preserved, explicit group reference unresolved.',
                        'Silverhill differs from Silverhall in original epilogue; Oldriver/Frozen Land spellings retained.',
                        'Blessing script excludes Undead/Demon/Elemental/MagicImmunity despite broad original wording.',
                        'Runtime choices, resource precedence, board triggers and layout not tested.']}
    path = ROOT / 'inspection/human-complete-xml-validation.json'
    path.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(f'PASS: 842 entries; {len(nodes)} levels, {len(groups)} dialogue groups, {len(boards)} boards, '
          f'{len(choices)} choices, {len(tasks)} tasks; {len(unlinked)} group without explicit reference.')


if __name__ == '__main__':
    main()
