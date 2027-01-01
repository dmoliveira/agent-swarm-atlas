"""Replay every score and check the expected repair counts independently."""
import csv
import itertools
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'bench'))
from remap import DOCS, FIELDS, OUTCOMES, decode, score

with (DOCS/'remap.csv').open() as file:
    rows = list(csv.DictReader(file))
assert len(rows) == len({(r['second'], r['worker'], r['method']) for r in rows}) == 384
for r, expected in zip(rows, score(), strict=True):
    assert r == {k:str(v) for k,v in expected.items()}
    kept, fixed, broken, missed, held_right, held_wrong = [int(r[k]) for k in OUTCOMES]
    right = {'trace':576, 'swap':0, 'order':24, 'alias':24}[r['worker']]
    assert kept + broken + held_right == right
    assert fixed + missed + held_wrong == 576 - right

expected = {
    'original':[624,0,0,1680,0,0],
    'vote':[624,0,0,1680,0,0],
    'replace':[576,48,48,1632,0,0],
    'one':[624,48,0,864,0,768],
}
for i in range(16):
    bits = f'{i:04b}'
    unique = bits in ('0101','0110','1001','1010')
    for permutation in itertools.permutations(FIELDS):
        assert decode(''.join(permutation), bits) == (FIELDS if unique else None)
    def totals(method):
        subset = [r for r in rows if r['second']==bits and r['method']==method]
        return [sum(int(r[k]) for r in subset) for k in OUTCOMES]
    for method, counts in expected.items():
        assert totals(method) == counts
    assert totals('rewire') == ([624,1680,0,0,0,0] if unique else [0,0,0,0,624,1680])
    if unique:
        assert totals('two') == [624,48,0,0,0,1632]
    elif bits == '0011':
        assert totals('two') == totals('one')
print('Verified 384 scores and all 24 permutations across 16 second rows')
