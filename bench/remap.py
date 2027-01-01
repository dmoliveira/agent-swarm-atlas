"""Score repair decisions against the frozen handoff cases."""
import csv
import itertools
from collections import Counter
from pathlib import Path

DOCS = Path(__file__).resolve().parents[1] / 'docs'
FIELDS = 'ABCD'
FIRST = '0011'
OUTCOMES = ('preserved', 'fixed', 'broken', 'missed', 'held_right', 'held_wrong')


def project(mapping, row):
    return ''.join(row[FIELDS.index(source)] for source in mapping)


def decode(mapping, second):
    # Identify the destination holding each source, then invert that wiring.
    signatures = list(zip(FIRST, second))
    seen = list(zip(project(mapping, FIRST), project(mapping, second)))
    if len(set(seen)) != len(seen):
        return None
    return ''.join(mapping[seen.index(sig)] for sig in signatures)


def decisions(case, second):
    base = case['base']
    options = [base, case['reordered'], case['renamed']]
    yield 'original', base
    yield 'replace', next((m for m in options if m != base), base)
    yield 'vote', Counter(options).most_common(1)[0][0]
    for name, tests in [('one', [FIRST]), ('two', [FIRST, second])]:
        yield name, next((m for m in options if all(project(m, t) == t for t in tests)), None)
    yield 'rewire', decode(base, second)


def outcome(base, result):
    if result is None:
        return 'held_right' if base == FIELDS else 'held_wrong'
    if base == FIELDS:
        return 'preserved' if result == FIELDS else 'broken'
    return 'fixed' if result == FIELDS else 'missed'


def score():
    with (DOCS/'handoffs.csv').open() as file:
        cases = list(csv.DictReader(file))
    for bits in itertools.product('01', repeat=4):
        second = ''.join(bits)
        counts = {}
        for case in cases:
            for method, result in decisions(case, second):
                key = (case['policy'], method)
                counts.setdefault(key, Counter())[outcome(case['base'], result)] += 1
        for (worker, method), totals in counts.items():
            yield dict(second=second, worker=worker, method=method,
                       **{key:totals[key] for key in OUTCOMES})


if __name__ == '__main__':
    rows = list(score())
    with (DOCS/'remap.csv').open('w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=rows[0], lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
