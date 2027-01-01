"""Replay the published cases and independently check expected mappings."""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'bench'))
from handoffs import OUT, trials

with OUT.open() as file:
    cases = list(csv.DictReader(file))
assert len(cases) == len({(r['policy'],r['order'],r['aliases']) for r in cases}) == 2304
for r, expected in zip(cases, trials(), strict=True):
    assert r == {k:str(v) for k,v in expected.items()}
    mapping = dict(trace='ABCD', swap='BACD', order=r['order'],
                   alias=''.join('ABCD'[r['aliases'].index(a)] for a in 'wxyz'))
    assert r['base'] == mapping[r['policy']]
    assert r['wrong'] == r['unique']
for wrong, counts in [('1',[0,552,552,1104,960,1680]), ('0',[0,24,24,48,0,0])]:
    subset = [r for r in cases if r['wrong'] == wrong]
    totals = [sum(int(r[k]) for r in subset) for k in ('repeat','reorder','rename','either','tied','unique')]
    assert totals == counts, totals
print('Verified all 2,304 handoffs and six checks')
