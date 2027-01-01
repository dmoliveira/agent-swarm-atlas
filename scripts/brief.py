"""Render the December comparisons and the matching static Results entries."""
import json
from html import escape
from pathlib import Path

docs = Path(__file__).resolve().parents[1] / 'docs'
papers = [p for p in json.loads((docs/'research.json').read_text()) if p.get('lab','').startswith('brief.html#')]
header = (docs/'changes.html').read_text().split('<header>')[1].split('</header>')[0]
header = header.replace('href="#review">Release notes','href="results.html#research">Studies')
page = ['''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Six coordination decisions · Agent Swarm Atlas</title>
<link rel="icon" href="assets/mark.svg"><link rel="stylesheet" href="style.css"><link rel="stylesheet" href="lab.css"><link rel="stylesheet" href="brief.css">
<link rel="stylesheet" href="navigation.css"><script defer src="navigation.js"></script></head><body class="tool"><header>'''+header+'''</header>
<main><div class="head"><div class="label"><i></i>Research brief / 28–31 December 2026</div>
<h1>Six coordination <em>decisions</em></h1>
<p>Where does coordination help? Compare each intervention with its own baseline. The six preprints measure different outcomes. Each chart uses its own units and shows results reported by the authors.</p>
<a id="compareSix" href="results.html?lab=brief&amp;view=table#research">Compare all six in a table or download CSV →</a></div>
<div class="cards">''']
details = []
for n,p in enumerate(papers,1):
    key = p['lab'].split('#')[1]
    links = ' · '.join(f'<a href="{escape(p[k])}">{name} ↗</a>' for k,name in
                      [('url','Paper'),('code','Code'),('dataset','Dataset'),('demo','Demo')] if k in p)
    if key == 'handoffs':
        links += ' · <a href="remap.html">Repair lab →</a>'
        links += ' · <a href="handoffs.html">Try the silent swap lab →</a>'
    date,title,authors,finding,trial,metric,limit = (escape(p[k]) for k in
        ('submitted','title','authors','finding','trial','metric','limit'))
    details.append(f'<details><summary>{date} · {title}</summary><p><b>{authors}</b> · {finding}</p><p><b>Try next</b> · {trial}</p>{links} · <a href="{p["lab"]}">Chart and limits →</a></details>')
    page.append(f'''<article id="{key}"><div class="stamp">{n:02} / {key.upper()} · {date}</div>
<h2>{title}</h2><small>{authors}</small><p>{finding}</p><figure><figcaption>{metric}</figcaption>''')
    for label,end,*rest in p['bars']:
        total,start,mid = (rest+[None]*3)[:3]
        start = start or 0
        scale = total or (30 if mid else 100)
        value = f'{end} / {total}' if total else f'{end}%'
        if start:
            value = f'{start}–{end}%'
        mark = ''
        if mid:
            value = f'+{mid} pp ({start}–{end})'
            mark = f'<b style="left:{mid/scale*100}%"></b>'
        assert 0 <= start < end <= scale
        page.append(f'''<div class="pair"><span>{escape(label)}</span><strong>{value}</strong></div>
<div class="track" aria-hidden="true"><i style="left:{start/scale*100}%;width:{(end-start)/scale*100}%"></i>{mark}</div>''')
    page.append(f'''<small>Scale 0–{scale}{" pp" if mid else "" if total else "%"}</small></figure>
<p><b>Interpretation</b> · {limit}</p><p><b>Try next</b> · {trial}</p><div class="links">{links}</div></article>''')
page.append('</div><footer><a href="results.html#research">All studies →</a> · <a href="radar.html">Research radar →</a></footer></main></body></html>')
(docs/'brief.html').write_text('\n'.join(page)+'\n')
results = docs/'results.html'
s = results.read_text()
start = s.index('<!-- brief:start -->') + len('<!-- brief:start -->')
end = s.index('<!-- brief:end -->', start)
results.write_text(s[:start]+'\n'+'\n'.join(details)+'\n'+s[end:])
