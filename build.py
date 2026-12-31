"""Refresh the Pages data from the repository root with python3 build.py."""
import csv,json,pathlib
def read(name):
    with open(name+'.csv',encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))
patterns=read('architecture-map')
projects=json.loads(pathlib.Path('swarm-catalog.json').read_text())
for p in read('additions'):
    projects.append(dict(name=p['project'].split('/')[-1],owner=p['project'].split('/')[0],
                         github=p['github'],license=p['license'],guide=p['guide'],form='Supplement',
                         pattern=p['pattern'],updated=p['date'],update_link=p['update'],claim=p['trial']))
assert len(set(p['github'].lower().rstrip('/') for p in projects))==170
assert len(patterns)==18 and len(projects)==171
pathlib.Path('docs/index.json').write_text(json.dumps([patterns,projects],ensure_ascii=False,separators=(',',':')))
