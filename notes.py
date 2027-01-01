"""Build the reading companion from the atlas Markdown sources with Pandoc."""

import re
import subprocess
from pathlib import Path


def read(name):
    return Path(name).read_text(encoding="utf-8")


def chapter(text, start, end):
    return text.split("## " + start + "\n", 1)[1].split("\n## " + end + "\n", 1)[0]


def render(text):
    html = subprocess.check_output(
        [
            "pandoc",
            "-f",
            "gfm",
            "-t",
            "html5",
            "--wrap=none",
            "--syntax-highlighting=none",
        ],
        text=True,
        input=text,
    )
    html = re.sub(
        r'href="((?!https:|#)[^"]+)"',
        r'href="https://github.com/dmoliveira/agent-swarm-atlas/blob/main/\1"',
        html,
    )
    return html.replace("<table>", '<div class="scroll"><table>').replace(
        "</table>", "</table></div>"
    )


def build():
    guide = read("field-guide.md")
    play = read("TECHNIQUES.md").split("[Runnable examples](try_swarms.py)", 1)[1]
    play = re.sub(
        r"```mermaid.*?```",
        """**Pin the version** → check release history, license and test records in parallel → join by project and version → publish if sources agree or flag for review.""",
        play,
        flags=re.DOTALL,
    )
    chapters = [
        (
            "start",
            "Choose a library",
            chapter(guide, "Which library to start with", "2026 chronology"),
        ),
        (
            "results",
            "Results and limits",
            chapter(guide, "What the results establish", "Hosted options"),
        ),
        ("practice", "Design a fair test", play),
        (
            "hosted",
            "Hosted options",
            chapter(guide, "Hosted options", "Migrations and exclusions"),
        ),
        (
            "migrations",
            "Migrations and exclusions",
            chapter(guide, "Migrations and exclusions", "Method and limitations"),
        ),
        (
            "methods",
            "Methods and coverage",
            chapter(guide, "Method and limitations", "Complete profiles")
            + "\n\n## How the second pass worked"
            + read("ADDITIONS.md").split("## How the second pass worked")[1]
            + "\n\n## Search record\n\n"
            + read("search-method.md")
            .split("\n", 1)[1]
            .replace("\n| Search phrase", "\n\n| Search phrase"),
        ),
        (
            "resources",
            "Code and data",
            """- [191 profiles](docs/catalog.csv) · [January activity timeline](ACTIVITY.md) · [2027 updates](https://dmoliveira.github.io/agent-swarm-atlas/#software/table/activity-desc?signal=any)
- [Weekly changes](https://dmoliveira.github.io/agent-swarm-atlas/changes.html) · [Snapshot method](ACTIVITY.md#weekly-history)
- [Worker crash study](bench/CRASH.md) · [Replay a race](https://dmoliveira.github.io/agent-swarm-atlas/crash.html)
- [Lost receipts and duplicate work](bench/RECEIPTS.md) · [Compare the ledger with the reply](https://dmoliveira.github.io/agent-swarm-atlas/receipts.html)
- [JavaScript to Python handoff study](bench/BRIDGE.md) · [Request replay](https://dmoliveira.github.io/agent-swarm-atlas/bridge.html)
- [18 Python demonstrations](patterns.py) and [three SDK checks](try_swarms.py)
- [Paper and implementation map](ARCHITECTURES.md) · [CSV](architecture-map.csv)
- [Original 140 profiles](field-guide.md) · [CSV](swarm-catalog.csv) · [JSON](swarm-catalog.json)
- [31 additional projects](ADDITIONS.md) · [CSV](additions.csv)
- [Release history](CHANGELOG.md)""",
        ),
    ]
    nav = (
        '<a href="benchmark.html">Benchmark lab ↗</a><a href="results.html">Compare results ↗</a>'
        + "".join(
            f'<a href="#{key}">{n:02} &nbsp; {title}</a>'
            for n, (key, title, _) in enumerate(chapters, 1)
        )
    )
    body = "".join(
        f'<section id="{key}"><span class="num">Chapter {n:02}</span><h2>{title}</h2>{render(text)}</section>'
        for n, (key, title, text) in enumerate(chapters, 1)
    )
    Path("docs/notes.html").write_text(
        f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Field notes · Agent Swarm Atlas</title>
<link rel="icon" href="assets/mark.svg"><link rel="stylesheet" href="style.css?v=1.4.0">
<body class="reading"><header><nav><a class="brand" href="./"><img src="assets/mark.svg" width="39" alt="">Agent Swarm Atlas</a>
<a class="git" href="./#software/table">Atlas →</a></nav></header>
<main><div class="intro"><div class="label"><i></i>2027 edition · Field guide</div><h1>Field <em>notes</em></h1>
<p>Choose a library, check the evidence and design a fair comparison. The original survey covers December 2026. See <a href="./#software/table/activity-desc?signal=any">January activity</a> for the 2027 check and <a href="bridge.html">the A2A lab</a> for cross-language handoffs.</p></div>
<div class="book"><aside id="contents">{nav}</aside><div class="chapters">{body}</div></div></main>
<a class="return" href="#contents">Contents ↑</a></body></html>""",
        encoding="utf-8",
    )
