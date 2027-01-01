"""Replay selectors on two inputs, grading only on the other four."""
import csv
import json
import sys
from collections import Counter
from io import StringIO
from pathlib import Path

from repairs import CASES, query
from selection import LATE, inspect_trial

folder = Path(__file__).resolve().parents[1] / 'docs' / 'experiments'
raw = [json.loads(line) for line in (folder/'race.jsonl').read_text().splitlines()]
audit = json.loads((folder/'selection.json').read_text())['race']
assert len(CASES) == 5 and LATE not in CASES

def choices(outputs, labels, vote):
    # Only the visible input and the chosen extra fixture reach the selectors.
    assert all(len(pair) == 2 for pair in outputs + labels)
    groups = Counter(pair for pair in outputs if None not in pair)
    joint = outputs.index(groups.most_common(1)[0][0]) if groups else vote
    first = next((i for i,c in enumerate(labels) if c[0]), vote)
    both = next((i for i,c in enumerate(labels) if all(c)), first)
    return [vote, joint, first, both]

def replay(row, saved):
    assert inspect_trial(row) == saved
    checks = saved['checks']
    assert all(len(c) == 6 for c in checks)
    outputs = [tuple(query(t['sql'], case) for case in CASES) for t in row['trace']]
    results = {}
    for probe in range(1,5):
        def pair(values):
            return (values[0], values[probe])
        selected = choices(list(map(pair, outputs)), list(map(pair, checks)), saved['selected'])
        passed = [all(c[k] for k in range(1,6) if k != probe) for c in checks]
        results[probe] = [(i,passed[i]) for i in selected]
    return results

data = [(s,replay(row,s)) for row,s in zip(raw,audit,strict=True) if s['width']>1]
out = StringIO()
writer = csv.writer(out,lineterminator='\n')
writer.writerow(['runtime','workers','probe','policy','candidate_runs','keys','attempts','changed','rescued','lost','passed'])
for arm in sorted({s['arm'] for s,_ in data}):
    for width in (2,4):
        for probe in range(1,5):
            pool = [a[probe] for s,a in data if s['arm']==arm and s['width']==width]
            assert len(pool)==24
            for k,name in enumerate(['vote','joint','sample','both']):
                changed = sum(a[k][0]!=a[0][0] for a in pool)
                wins = sum(a[k][1] and not a[0][1] for a in pool)
                losses = sum(a[0][1] and not a[k][1] for a in pool)
                passed = sum(a[k][1] for a in pool)
                assert passed == sum(a[0][1] for a in pool)+wins-losses
                writer.writerow([arm,width,probe+1,name,width*(1+k%2),[0,0,1,2][k],len(pool),changed,wins,losses,passed])
target=folder/'verification.csv'
if '--check' in sys.argv:
    assert target.read_text()==out.getvalue(), 'Rebuild with python3 bench/verification.py'
else:
    target.write_text(out.getvalue())
