"""Build a self-contained reference from the checked-in Atlas snapshots."""
import csv
import json
import re
import sys
from html import escape
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
SITE = "https://dmoliveira.github.io/agent-swarm-atlas/"
CODE = "https://github.com/dmoliveira/agent-swarm-atlas/blob/main/"
sections = {"lessons": "Experiments", "research": "Research", "tools": "Tools", "patterns": "Techniques"}
records = {k: [] for k in sections}
index = {}
search = []


def table(file):
    with file.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def link(label, url):
    if not url:
        return ""
    assert url.startswith(("https://", "#")), url
    return f'<a href="{escape(url)}">{escape(label)}</a>'


def add(section, key, title, tag, lead, facts, links):
    slug = section + "-" + re.sub("[^a-z0-9]+", "-", key.lower()).strip("-")
    assert (section,key) not in index and slug not in index.values(), key
    index[section,key] = slug
    destination = {
        'tools': './#software/table/desc?item='+quote(key, safe=''),
        'research': 'fieldbook.html#'+slug,
        'lessons': 'handbook.html#'+key,
        'patterns': 'results.html#result-'+key,
    }[section]
    keywords = ' '.join(v for k,v in facts if k in ('Steward','License','Tools','Related techniques','Source') and v)
    search.append(dict(title=title, group=sections[section], tag=tag, terms=lead+' '+keywords, href=destination))
    terms = ''.join(f'<dt>{escape(label)}</dt><dd>{escape(value)}</dd>'
                    for label, value in facts if value)
    sources = ''.join(link(label, url) for label, url in links if url)
    records[section].append(f'''<details id="{slug}"><summary><small>{escape(tag)}</small>
<strong>{escape(title)}</strong><span>{escape(lead)}</span></summary>
<dl>{terms}</dl><div class="refs">{sources}{link("Permalink", "#"+slug)}</div></details>''')


for r in table(DOCS/'handbook.csv'):
    add('lessons', Path(r['Lab']).stem, r['question'], r['evidence'], r['Lesson'],
        [(k,r[k]) for k in ('Tools','Result','Limit','Next test','command')],
        [(k,r[k]) for k in ('Lab','Scores','Methods','Check','Related paper')])

patterns = {int(p['id']):p for p in table(ROOT/'architecture-map.csv')}
for r in json.loads((DOCS/'research.json').read_text()):
    titles = [patterns[i]['technique'] for i in r['topics']]
    links = [('Paper',r['url']),('Code',r.get('code')),('Dataset',r.get('dataset')),
             ('Demo',r.get('demo')),('Atlas page',SITE+r['lab'] if r.get('lab') else None)]
    links.extend((patterns[i]['technique'],'#patterns-'+str(i)) for i in r['topics'])
    add('research', r['title'], r['title'], r.get('submitted',r['date'])+' · '+r['authors'],
        r['finding'], [('Interpretation',r.get('limit')),('Proposed test',r['trial']),
                       ('Related techniques',', '.join(titles))], links)

for r in table(DOCS/'catalog.csv'):
    add('tools', r['name'], r['name'], ' · '.join((r['record'],r['form'],r['stack'])),
        r['claim'], [('Steward',r['author_team_and_steward']),('License',r['license']),
        ('Access',r['openness']+' · '+r['cost']),('Service costs',r['services']),
        ('Documented result',r['result']),('Impact',r['impact']),('Get started',r['how_to_use']),
        ('Install',r['install']),('Follow-up',r['follow_up']),
        ('Catalog snapshot',r['updated']+' · '+r['version']),
        ('Activity',r['change_2027']),('Adoption check',r['check_2027'])],
        [(label,r[k]) for label,k in [('GitHub','github'),('Guide','guide'),('License','license_link'),
         ('Pricing','pricing_link'),(r['artifact_kind'],'artifact_link'),('Update','update_link'),
         ('Release','release_url'),('Preview','preview_url'),('Commit','commit_url')]])

for r in sorted(json.loads((DOCS/'results.json').read_text()),key=lambda r:r['date'],reverse=True):
    p = patterns[r['id']]
    assert p['technique'] == r['name']
    unit = '%' if r.get('unit') == 'pp' else ''
    values = ' · '.join(f'{label} {value}{unit}' for label,value in r.get('scores',[]))
    add('patterns',str(r['id']),r['name'],r['date']+' · '+r['group'],p['claim'],
        [('Source',p['paper']),('Setting',r['task']),('Measure',r['metric']+' · '+r['location']),
         ('Reported evidence',values or r['observation']),('Impact',r['impact']),('Limit',r['limit']),
         ('Try next',r['experiment']),('Code relationship',p['relationship'])],
        [('Source',r['source']),('GitHub',p['github']),('Example',p['example']),('Python demo',CODE+r['demo'])])

paths = [
    ('Should we add voters?', 'Start with one worker and log every candidate. If a correct answer exists but loses the vote, test the selector before buying more calls.',
     'What do additional agents buy?', 'MassGen','1','benchmark'),
    ('Can we trust a handoff?', 'Rename the fields and compare where each value came from. If both versions agree, test them on a trusted example with distinct values.',
     'GraphMeta','LangGraph','13','handoffs'),
    ('Should we retry a write?', 'Distinguish an explicit refusal from a lost response. Before resending, look up the original operation and check the receiver’s ledger.',
     'Retry Safety in LLM Agents','Temporal Python SDK','17','receipts'),
    ('Where did the time go?', 'Measure tool waiting time and the cost of resuming work. Vary the number of available slots before choosing a scheduler.',
     'MAServeBench','Ray','10','capacity'),
    ('Is the network the bottleneck?', 'Separate endpoint discovery, message delivery and inference time. Compare request counts under the same endpoint changes.',
     'The Cost of a Hop','A2A JavaScript SDK','11','bridge')
]
routes = []
for n,(question,action,*keys) in enumerate(paths,1):
    links = ''.join(link(label,'#'+index[group,key]) for group,label,key in zip(('research','tools','patterns','lessons'),
        ('Study',keys[1],patterns[int(keys[2])]['technique'],'Atlas result'),keys,strict=True))
    routes.append(f'<article><small>Decision 0{n}</small><h3>{question}</h3><p>{action}</p><div class="refs">{links}</div></article>')

buttons = []
content = []
for k,title in sections.items():
    count = len(records[k])
    buttons.append(f'<button data-group="{k}">{title} · {count}</button>')
    content.append(f'<section id="chapter-{k}" data-section="{k}"><h2>{title}</h2>'+ '\n'.join(records[k])+'</section>')
assert [len(v) for v in records.values()] == [17,73,191,18]
html = (ROOT/'scripts/reader.template').read_text()
for name,items in [('ROUTES',routes),('BUTTONS',buttons),('CONTENT',content)]:
    html = html.replace('<!--'+name+'-->','\n'.join(items))
target = DOCS/'fieldbook.html'
if '--check' in sys.argv:
    if target.read_text() != html:
        raise SystemExit('Rebuild with python3 scripts/reader.py')
else:
    target.write_text(html)

target = DOCS / 'search.json'
content = json.dumps(search, ensure_ascii=False, separators=(',', ':')) + '\n'
if '--check' in sys.argv:
    if target.read_text() != content:
        raise SystemExit('Stale search index. Run python3 scripts/reader.py')
else:
    target.write_text(content)
