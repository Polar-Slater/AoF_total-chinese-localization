"""Audit display-only XML patches and create fixtures for CheckMinigameScripts.java."""
import argparse
import hashlib
import itertools
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import zipfile
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from minigame_localization import HELPER_PREFIX

ROOT = Path(__file__).resolve().parents[1]
CARD_EN = dict(zip(range(2, 9), ['SEVEN', 'EIGHT', 'NINE', 'JACK', 'QUEEN', 'KING', 'ACE']))
CARD_ZH = dict(zip(range(2, 9), ['7', '8', '9', 'J', 'Q', 'K', 'A']))


def expected(value, n):
    if value in ('first', 'second', 'third'):
        return {'first': '第一个杯子', 'second': '第二个杯子', 'third': '第三个杯子'}[value]
    if '.replaceAll' in value:
        return CARD_ZH[n]
    if '.concat' in value:
        if value.startswith("'NO_CARD_'"):
            return '无有效牌：' + CARD_ZH[n]
        if value.startswith("'HIGHEST_CARD_'"):
            return '高牌：' + CARD_ZH[n]
        for start, name in [('PAIR', '一对'), ('THREE', '三条'), ('FOUR', '四条')]:
            if value.startswith("'" + start):
                return name + '（' + CARD_ZH[n] + '）'
    exchange = ['Gambler_exchanged_no_cards', 'one_card_(+50_gp)', 'two_cards_(+100_gp)',
                'three_cards_(+150_gp)', 'four_cards_(+200_gp)']
    if value in exchange:
        count = exchange.index(value)
        return f'换了{count}张牌（追加{count * 50}金币）' if count else '未换牌'
    if '_or_' in value:
        a, b, c = re.findall(r'\d+', value)
        return f'{a}、{b}或{c}'
    if value == 'Red_(odd_numbers)':
        return '红色（奇数）'
    if value == 'Black_(even_numbers)':
        return '黑色（偶数）'
    raise ValueError(f'Uncovered expression: {value}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game', type=Path, required=True)
    parser.add_argument('--fixture', type=Path, required=True, help='Ignored local XML fixture destination')
    args = parser.parse_args()
    spec = json.loads((ROOT / 'translation/minigame-script-patches.json').read_text(encoding='utf-8'))
    fixture = ET.Element('cases')
    summary = []
    def case(before, after, result, variables):
        node = ET.SubElement(fixture, 'case', before=before, after=after, expected=result)
        for helper in dict.fromkeys(re.findall(r'\$\{(aofzh-minigame-[^}]+)\}', after)):
            ET.SubElement(node, 'init', name=helper, script='${[aofzhminigames.' + helper[len(HELPER_PREFIX):] + ']}')
        for name, (en, zh) in variables.items():
            ET.SubElement(node, 'var', name=name, en=en, zh=zh)
    with zipfile.ZipFile(args.game / 'aof-data.zip') as bundle:
        for entry in spec['files']:
            directory = 'com/aof/resource/campaign/level/shared/'
            data = bundle.read(directory + entry['source'])
            assert hashlib.sha256(data).hexdigest() == entry['sha256']
            original = ET.fromstring(data)
            target = ROOT / 'pilot-mod' / directory / entry['source'].replace('shared-game-', 'aofzh-minigame-')
            patched = ET.parse(target).getroot()
            for trigger in patched.iter('triggers'):
                initialized = set()
                for command in list(trigger):
                    if command.tag != 'commands':
                        continue
                    text = command.text or ''
                    if text.startswith('set-val ' + HELPER_PREFIX):
                        _, name, script = text.split(' ', 2)
                        assert not command.attrib
                        assert script == '${[aofzhminigames.' + name[len(HELPER_PREFIX):] + ']}'
                        assert name not in initialized
                        initialized.add(name)
                        trigger.remove(command)
                    else:
                        assert set(re.findall(r'\$\{(aofzh-minigame-[^}]+)\}', text)) <= initialized
            left, right = list(original.iter()), list(patched.iter())
            assert len(left) == len(right)
            changed = 0
            for a, b in zip(left, right):
                assert a.tag == b.tag and a.attrib == b.attrib and (a.tail or '').strip() == (b.tail or '').strip()
                if (a.text or '').strip() == (b.text or '').strip():
                    continue
                assert a.tag == 'commands'
                cmd, var, before = a.text.strip().split(' ', 2)
                cmd2, var2, after = b.text.strip().split(' ', 2)
                assert cmd == cmd2 == 'set-val' and var == var2
                assert var == 'game-cups-result' or var.endswith('-label') or '-card-label-' in var or var.startswith('game-roulette-select-numbers-')
                # No condition, calculation or gameplay placeholder may change.
                assert re.findall(r'\$\{(?!\[)[^}]+\}', before) == re.findall(r'\$\{(?!\[|aofzh-minigame-)[^}]+\}', after)
                changed += 1
                for n in range(2, 9):
                    variables = {}
                    for key in re.findall(r'\$\{([^}]+)\}', before):
                        variables[key] = (CARD_EN[n], CARD_ZH[n]) if key.endswith('-label') else (str(n), str(n))
                    case(before, after, expected(before, n), variables)
                if var == 'game-cards-player-hand-label':
                    for hand in itertools.product(range(2, 9), repeat=4):
                        values = ','.join(map(str, hand))
                        case(before, after, ' '.join(CARD_ZH[n] for n in hand),
                             {'game-cards-player-hand': (values, values)})
            summary.append({'file': entry['source'], 'changed_display_commands': changed})
    args.fixture.parent.mkdir(parents=True, exist_ok=True)
    ET.ElementTree(fixture).write(args.fixture, encoding='utf-8', xml_declaration=True)
    report = {'fixture_cases': len(fixture), 'all_four_card_hands': 7 ** 4, 'files': summary,
              'checks': ['current archive hashes', 'all non-display XML unchanged',
                         'original variable references preserved', 'seven ranks and all four-card hands'],
              'java_execution': 'Run CheckMinigameScripts.java separately', 'in_game_test': 'Deferred'}
    (ROOT / 'inspection/minigames-script-audit.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
