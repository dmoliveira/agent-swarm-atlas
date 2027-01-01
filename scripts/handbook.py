"""Generate the repository and Pages handbook from one reviewed set of notes."""
import csv
import io
import json
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = 'https://dmoliveira.github.io/agent-swarm-atlas/'
REPO = 'https://github.com/dmoliveira/agent-swarm-atlas/blob/main/'
docs = ROOT / 'docs'
with (ROOT/'bench/handbook.psv').open() as source:
    rows = list(csv.DictReader(source, delimiter='|'))
papers = json.loads((docs/'research.json').read_text())
with (docs/'catalog.csv').open() as source:
    software = list(csv.DictReader(source))
assert len(rows) == len({r['lab'] for r in rows}) == 17
kinds = {
    'Model trial':'Local inference with recorded outputs. Some comparisons regrade the same replies.',
    'Controlled test':'Executed code with deliberately chosen failures or inputs.',
    'Replay':'New decisions scored on frozen cases without generating new answers.',
    'Simulation':'An assumed schedule or network. Rounds and bytes are specific to the model.'
}
guides = [
    ('Research',f'{len(papers)} follow-up studies','Read author-reported results and check the cited paper for the baseline, unit and population.','results.html?view=table#research'),
    ('Tools',f'{len(software)} software profiles','Check maintainers, license, hosting costs and release links. A profile alone does not establish performance.','./#software/table'),
    ('Techniques','18 coordination patterns','Follow the link from each architecture to its claim, paper, implementation and demo.',REPO+'ARCHITECTURES.md'),
    ('Methods','Reproduction guide','Separate offline checks of saved predictions from new inference. Check model revisions and fixtures before rerunning.',REPO+'bench/README.md')
]
intro = 'Start with a decision. Read the measured result alongside its limit, then open the scores or replay the check. Entries follow Atlas release order, newest first. Reused cases mean the trial counts cannot be added together.'
advice = [
    ('Adding workers','Log individual candidates and the final choice. If every candidate fails, changing the vote cannot help. Track extra turns even when pass counts stay flat.','diversity'),
    ('Retrying a write','Check whether the worker started. A rejected address and a missing reply require different recovery rules. Count committed effects separately from receipts.','receipts'),
    ('Choosing a scheduler','Decide which deadlines matter and how much late work is worth. Compare a fixed rule before adding adaptive scheduling.','value'),
    ('Repairing a handoff','Separate the warning from the repair. Track newly broken answers and cases held for review alongside fixes.','remap')
]

def write(path, content):
    if '--check' in sys.argv:
        if not path.exists() or path.read_text() != content:
            raise SystemExit(f'Stale {path.name}. Run python3 scripts/handbook.py')
    else:
        path.write_text(content)

def absolute(url):
    return url if url.startswith('https://') else SITE+url.removeprefix("./")

def link(label,url):
    return f'<a href="{escape(url)}">{escape(label)}&nbsp;↗</a>'

md = ['# Agent Swarm Atlas · Research handbook',intro,'[Read the complete fieldbook]('+SITE+'fieldbook.html) · [Download the offline edition](https://github.com/dmoliveira/agent-swarm-atlas/releases/download/v4.9.0/fieldbook.html)','[Search the handbook]('+SITE+'handbook.html) · [Download the evidence table]('+SITE+'handbook.csv)','## Where to start']
page = ['''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Research handbook · Agent Swarm Atlas</title>
<meta name="description" content="Find the question, tools, measurements, limitations and practical lessons behind 17 Atlas experiments.">
<link rel="icon" href="assets/mark.svg"><link rel="stylesheet" href="style.css"><link rel="stylesheet" href="lab.css"><link rel="stylesheet" href="handbook.css"><script defer src="handbook.js"></script><link rel="stylesheet" href="navigation.css"><script defer src="navigation.js"></script></head>
<body class="tool"><header><nav><a class="brand" href="./"><img src="assets/mark.svg" width="39" alt="">Agent Swarm Atlas</a><a href="#lessons">Lessons</a><a href="#studies">Experiments</a><a class="git" href="./">Atlas ↗</a></nav></header>
<main><div class="head"><div class="label"><i></i>Field notes / Research and practice</div>
<h1>Research <em>handbook</em></h1><p>'''+intro+'</p><p><a href="fieldbook.html">Read all 299 entries →</a> · <a href="fieldbook.html" download>Download the offline fieldbook ↓</a></p></div><div class="sources">']
for name,title,desc,url in guides:
    md.append(f'- **{name}** · [{title}]({absolute(url)}) — {desc}')
    page.append(f'<section><small>{name}</small><h3>{link(title,url)}</h3><p>{desc}</p></section>')
page.append('</div><h2 id="lessons">Four decisions to start with</h2><div class="decisions">')
md.append('## Lessons for practice')
for name,desc,lab in advice:
    assert lab in {r['lab'] for r in rows}
    md.append(f'**{name}** · {desc} [Open the experiment]({SITE}{lab}.html)')
    page.append(f'<section><h3>{link(name,lab+".html")}</h3><p>{desc}</p></section>')
md.append('## Reading the evidence')
page.append('</div><h2 id="studies">17 experiments</h2><details class="explain"><summary>What does each evidence type mean?</summary>')
for kind,desc in kinds.items():
    md.append(f'- **{kind}** · {desc}')
    page.append(f'<p><b>{kind}</b> · {desc}</p>')
md.append('Run the listed checks from the repository root. These verify saved data and do not request model inference. Related papers give context. Their results are separate from the local numbers.')
page.append('''<p>Related papers give context. The numbers below come from Atlas. Run checks from the repository root to verify saved evidence without new model calls.</p></details>
<div class="row" id="controls" hidden><label>Search experiments<input type="search" id="query" placeholder="SQLite, deadlines, votes…"></label><label>Evidence<select id="kind"><option value="">All evidence</option>'''+''.join(f'<option>{k}</option>' for k in kinds)+'''</select></label><button id="reset">Clear</button><a id="share" href="#studies">Share view ↗</a><a href="handbook.csv" download>All records ↓ CSV</a></div>
<p id="count" role="status"></p><div id="records">''')
export = []
for row in rows:
    lab,kind = row['lab'],row['kind']
    assert kind in kinds and all(row[k] for k in row if k!='related')
    check = 'tests/'+('validate' if row['check']=='validate' else 'check_'+row['check'])+'.py'
    method = 'bench/'+row['method']+'.md'
    files = [docs/(lab+'.html'),docs/row['data'],ROOT/method,ROOT/check]
    assert all(f.is_file() for f in files),files
    links = {'Lab':lab+'.html','Scores':row['data'],'Methods':REPO+method,'Check':REPO+check}
    if row['related']:
        paper, = [p for p in papers if p['title'].startswith(row['related'])]
        links['Related paper'] = paper['url']
    cmd='python3 '+check
    fields={'Tools':'tools','Result':'result','Lesson':'lesson','Limit':'limit','Next test':'next'}
    export.append(dict(evidence=kind,question=row['question'],**{k:row[v] for k,v in fields.items()},command=cmd,**{k:absolute(v) for k,v in links.items()}))
    md.append('## '+row['question'])
    md.append(f'**{kind}** · '+ ' · '.join(f'[{k}]({absolute(v)})' for k,v in links.items()))
    md.extend(f'**{k}** · {row[v]}' for k,v in fields.items())
    md.append(f'Check with `{cmd}`.')
    r={k:escape(v) for k,v in row.items()}
    page.append(f'''<article id="{lab}" data-kind="{kind}"><small>{kind}</small><h3>{r["question"]}</h3>
<p class="tools">{r["tools"]}</p><p><b>Result</b> · {r["result"]}</p><p class="lesson"><b>Lesson</b> · {r["lesson"]}</p>
<details><summary>Limits, next test and replay</summary><p><b>Limit</b> · {r["limit"]}</p><p><b>Next test</b> · {r["next"]}</p><code>{cmd}</code></details>
<div class="links">'''+''.join(link(k,v) for k,v in links.items())+'</div></article>')
page.append('</div><footer>'+link('Repository handbook',REPO+'HANDBOOK.md')+' · '+link('Weekly changes','changes.html')+' · '+link('Results','results.html')+'</footer></main></body></html>')
md.extend(['## Keeping the handbook current','Edit [the reviewed entries](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/bench/handbook.psv), then run `python3 scripts/handbook.py` and `python3 scripts/handbook.py --check`. Keep the comparator, denominator, evidence type, limits and next test together. Record corrections in [the changelog](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/CHANGELOG.md).'])
buf=io.StringIO()
writer=csv.DictWriter(buf,fieldnames=export[0].keys(),lineterminator='\n')
writer.writeheader()
writer.writerows(export)
write(docs/'handbook.csv',buf.getvalue())
write(docs/'handbook.html','\n'.join(page)+'\n')
write(ROOT/'HANDBOOK.md','\n\n'.join(md)+'\n')
