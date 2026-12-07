"""Check numeric gates for the supplied teaching fixture, not authorization."""
import csv
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

GROUPS = ('faq', 'navigation')
MINIMUM = {'offline': 20, 'shadow': 10, 'live': 25}
FIELDS = ('case_id', 'window', 'group', 'q1_pass', 'manual_full_minutes',
          'assisted_full_minutes')


def evaluate(rows):
    """Raise on invalid outcomes rather than dropping rows or imputing zeros."""
    buckets = defaultdict(list)
    seen = set()
    for row in rows:
        identity, window, group, score, manual, assisted = (row.get(k) for k in FIELDS)
        if not identity or identity in seen or window not in MINIMUM or group not in GROUPS:
            raise ValueError('missing/duplicate ID or unknown window/group')
        seen.add(identity)
        if score not in ('0', '1'):
            raise ValueError(f'{identity}: missing or invalid Q1 score')
        try:
            manual, assisted = Fraction(manual), Fraction(assisted)
        except (TypeError, ValueError, ZeroDivisionError) as error:
            raise ValueError(f'{identity}: missing or invalid effort') from error
        if manual <= 0 or assisted <= 0:
            raise ValueError(f'{identity}: effort must be positive')
        buckets[window, group].append((int(score), manual, assisted))

    results = {}
    for window, minimum in MINIMUM.items():
        groups = {group: buckets[window, group] for group in GROUPS}
        if any(len(records) < minimum for records in groups.values()):
            raise ValueError(f'{window}: insufficient evidence per group')
        records = groups['faq'] + groups['navigation']
        manual = sum(r[1] for r in records)
        assisted = sum(r[2] for r in records)
        rates = {group: Fraction(sum(r[0] for r in subset), len(subset))
                 for group, subset in groups.items()}
        total = Fraction(sum(r[0] for r in records), len(records))
        results[window] = {
            'n': len(records), 'rates': rates, 'total': total,
            'manual_minutes': manual, 'assisted_minutes': assisted,
            'numeric_gate': min(total, *rates.values()) >= Fraction(9, 10)
            and assisted <= manual * Fraction(4, 5),
        }
    return results


def load_cases():
    with Path(__file__).with_name('cases.csv').open(encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != list(FIELDS):
            raise ValueError('unexpected case columns')
        rows = list(reader)
        if any(None in row for row in rows):
            raise ValueError('extra case cells')
        return rows


def main():
    rows = load_cases()
    results = evaluate(rows)
    # Compare with the independent worked answer, not values derived from results.
    expected = {
        'offline': (40, Fraction(19, 20), Fraction(18, 20), Fraction(37, 40), 400, 320),
        'shadow': (20, Fraction(9, 10), Fraction(9, 10), Fraction(18, 20), 200, 160),
        'live': (50, Fraction(24, 25), Fraction(23, 25), Fraction(47, 50), 500, 400),
    }
    for window, r in results.items():
        observed = (r['n'], r['rates']['faq'], r['rates']['navigation'], r['total'],
                    r['manual_minutes'], r['assisted_minutes'])
        if observed != expected[window] or not r['numeric_gate']:
            raise SystemExit(f'FAIL: {window} disagrees with worked answer: {observed}')
        print(f'{window}: n={r["n"]}; Q1={float(r["total"]):.1%}; '
              f'full effort {r["manual_minutes"]}/{r["assisted_minutes"]} min (manual/assisted)')
    print(f'PASS: {len(rows)} synthetic records; arithmetic and declared gates agree')
    print('Numeric gates only. The day 28 incident requires a pause; no stage is authorized.')


if __name__ == '__main__':
    main()
