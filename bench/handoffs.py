"""Exhaust all four-field handoffs and execute their mappings in SQLite."""
import csv
import itertools
import sqlite3
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / 'docs' / 'handoffs.csv'
FIELDS = 'ABCD'
ALIASES = 'wxyz'
POLICIES = ('trace', 'swap', 'order', 'alias')


def resolve(policy, order, aliases):
    # Aliases are indexed by source identity, independent of display position.
    source = dict(zip(aliases, FIELDS))
    if policy == 'order':
        ports = [aliases[FIELDS.index(field)] for field in order]
    elif policy == 'alias':
        ports = sorted(aliases)
    elif policy == 'swap':
        ports = [aliases[i] for i in (1, 0, 2, 3)]
    else:
        ports = aliases
    return ''.join(source[p] for p in ports)


def trials():
    db = sqlite3.connect(':memory:')
    try:
        db.execute('CREATE TABLE sample(A,B,C,D)')
        samples = [(5,5,8,8), (5,6,8,9)]
        db.executemany('INSERT INTO sample VALUES (?,?,?,?)', samples)
        for policy, order, aliases in itertools.product(POLICIES,
                itertools.permutations(FIELDS), itertools.permutations(ALIASES)):
            order, aliases = ''.join(order), ''.join(aliases)
            base = resolve(policy, order, aliases)
            repeat = resolve(policy, order, aliases)
            moved = resolve(policy, order[1:]+order[:1], aliases)
            renamed = resolve(policy, order, aliases[1:]+aliases[:1])
            query = 'SELECT ' + ','.join(base) + ' FROM sample ORDER BY rowid'
            tied, unique = db.execute(query).fetchall()
            yield dict(policy=policy, order=order, aliases=aliases, base=base,
                       reordered=moved, renamed=renamed, wrong=int(base != FIELDS),
                       repeat=int(base != repeat), reorder=int(base != moved),
                       rename=int(base != renamed), either=int(base != moved or base != renamed),
                       tied=int(tied != samples[0]), unique=int(unique != samples[1]))
    finally:
        db.close()


if __name__ == '__main__':
    rows = list(trials())
    with OUT.open('w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=rows[0], lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
