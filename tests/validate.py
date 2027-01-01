"""Validate relationships between public pages, study records and raw trials."""

import csv
import itertools
import json
import random
from collections import Counter
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit


class Links(HTMLParser):
    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k in ("href", "src") and v:
                path = urlsplit(v)
                if not path.scheme and path.path:
                    assert (Path("docs") / path.path).exists(), v


for page in Path("docs").glob("*.html"):
    Links().feed(page.read_text())


def data(name):
    return json.loads((Path("docs") / (name + ".json")).read_text())


patterns, projects = data("index")
assert len({p["name"] for p in projects}) == 171
assert all(p["how_to_use"] and p["stack"] for p in projects)
studies = data("research")
assert len(studies) == len({p["url"] for p in studies}) == 46
assert len(data("failures")) == 18
dates = [p.get("submitted", p["date"]) for p in studies]
assert dates == sorted(dates, reverse=True)
techniques = {int(p["id"]) for p in patterns}
assert {i for p in studies for i in p["topics"]} == techniques
research = Path("docs/results.html").read_text()
research = research.split('<section id="research" class="method">')[-1].split("</section>")[0]
for paper, detail in zip(studies, research.split("<details>")[1:], strict=True):
    assert paper["topics"] and paper["url"] in detail and paper["title"] in detail
    assert paper["authors"] in detail and paper.get("submitted", paper["date"]) in detail
    assert paper["finding"] in unescape(detail) and paper["trial"] in unescape(detail)
    if "code" in paper:
        assert paper["code"].startswith("https://github.com/") and paper["code"] in detail
    if paper.get("lab", "").startswith(("value.html", "workflows.html", "capacity.html", "guide.html")):
        lab_page = (Path("docs") / urlsplit(paper["lab"]).path).read_text()
        for field in ("submitted", "authors", "url", "finding", "trial"):
            assert paper[field] in lab_page and (field == "submitted" or paper[field] in detail)
    if "lab" in paper:
        assert paper["lab"] in unescape(detail)
routes = data("guide")
assert len(routes) == 6 and sum(len(t["paths"]) for t in routes.values()) == 11
for task, topic in routes.items():
    assert len(set(topic["projects"])) == 3
    assert set(topic["projects"]) <= {p["name"] for p in projects}
    assert set(topic["topics"]) <= techniques
    for choice in topic["paths"].values():
        page = urlsplit(choice["lab"])
        body = (Path("docs") / page.path).read_text()
        assert not page.fragment or f'id="{page.fragment}"' in body
        assert choice["finding"] or task == "tools"
        assert choice["limit"] and choice["trial"] and choice["advice"]
        assert len(choice["layers"][0]) == len(choice["layers"][-1]) == 1
        assert sum(map(len, choice["layers"])) <= 12
        assert all(layer and all(0 < len(n) <= 14 for n in layer) for layer in choice["layers"])
for study in studies:
    if study.get("lab", "").startswith("guide.html"):
        from urllib.parse import parse_qs
        args = parse_qs(urlsplit(study["lab"]).query)
        assert args["task"][0] in routes
        if "path" in args:
            assert args["path"][0] in routes[args["task"][0]]["paths"]

assert len(data("results")) == len(patterns) == 18
assert sum(len(r.get("scores", [])) for r in data("results")) == 42
assert (
    sum(
        any(v < r["scores"][0][1] for _, v in r.get("scores", []))
        for r in data("results")
    )
    == 8
)
import sys

sys.path.insert(0, str(Path("bench").resolve()))
from coding import check
from run import TASKS, VALUES

assert check("x**2", lambda x: x * x)
assert not check("x**3", lambda x: x * x)
for name, *parts in TASKS:
    values = [-3, 0, 3] if name == "rounding" else VALUES
    for part in parts:
        # Evaluate only the two developer-authored fixture alternatives.
        choices = [
            eval(
                "lambda x:" + expr,
                {"__builtins__": {}, "min": min, "max": max, "int": int, "abs": abs},
            )
            for expr in part[1:3]
        ]
        assert sum([fn(v) for v in values] == part[3] for fn in choices) == 1, name
counts = {}
for suite, expected in [("local", 270), ("coding", 54), ("neutral", 54)]:
    rows = list(
        map(json.loads, Path("docs/runs/" + suite + ".jsonl").read_text().splitlines())
    )
    assert len(rows) == expected
    assert all(
        r["tokens"] == sum(t["input"] + t["output"] for t in r["trace"]) for r in rows
    )
    assert len({(r["task"], r["arm"], r["repeat"]) for r in rows}) == expected
    assert all(len(r["trace"]) == r["turns"] for r in rows)
    counts[suite] = sum(x["outcome"] == "pass" for x in rows)
    if suite == "local":
        for row in rows:
            task = [
                "numeric",
                "bounds",
                "rounding",
                "clamp",
                "parity",
                "distance",
            ].index(row["task"])
            choices = list(itertools.product([1, 2], repeat=2))
            random.Random(2027 + row["repeat"] * 100 + task).shuffle(choices)
            correct = [(1, 2), (2, 1), (2, 2), (1, 1), (2, 2), (1, 2)][task]
            assert (row["outcome"] == "pass") == (
                choices["ABCD".index(row["choice"])] == correct
            )
    if suite == "neutral":
        assert sum("initial_outcome" in r for r in rows) == 3
assert list(counts.values()) == [44, 7, 12], counts
replays = list(csv.DictReader(Path("docs/runs/replay.csv").read_text().splitlines()))
assert Counter((r["layout"], r["conflict"]) for r in replays) == {
    ("shared", "1"): 18,
    ("separate", "0"): 18,
}
print("Atlas data, 378 runs and 36 Git replays verified")
