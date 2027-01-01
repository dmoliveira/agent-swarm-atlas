"""Summarize unanimous sample outputs in the frozen SQL race, without inference."""
import csv
import json
import sys
from io import StringIO
from pathlib import Path

folder = Path(__file__).resolve().parents[1] / 'docs' / 'experiments'
race = json.loads((folder / 'selection.json').read_text())['race']
out = StringIO()
writer = csv.writer(out, lineterminator='\n')
writer.writerow(['runtime','workers','checks','attempts','unanimous','sample_miss','later_miss','pass'])
for arm in sorted({r['arm'] for r in race}):
    for width in (2, 4):
        pool = [r for r in race if r['arm'] == arm and r['width'] == width]
        assert len(pool) == len({(r['task'],r['repeat']) for r in pool}) == 24
        agreed = [r for r in pool if len(set(r['groups'])) == 1 and 0 not in r['groups']]
        for n in (6, 5):
            checks = [r['checks'][r['selected']][:n] for r in agreed]
            early = sum(not c[0] for c in checks)
            late = sum(c[0] and not all(c) for c in checks)
            passed = sum(all(c) for c in checks)
            assert early + late + passed == len(agreed)
            writer.writerow([arm,width,n,len(pool),len(agreed),early,late,passed])
target = folder / 'agreement.csv'
if '--check' in sys.argv:
    assert target.read_text() == out.getvalue(), 'Run python3 scripts/agreement.py'
else:
    target.write_text(out.getvalue())
