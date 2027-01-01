"""Validate relationships between public pages, study records and raw trials."""

import csv
import itertools
import json
import random
from collections import Counter
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


class Links(HTMLParser):
    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k in ("href", "src") and v:
                path = urlsplit(v)
                if not path.scheme and path.path:
                    assert (Path("docs") / path.path).exists(), v


menu = Path("docs/navigation.js").read_text()
for page in Path("docs").glob("*.html"):
    if page.name != "fieldbook.html":
        markup = page.read_text()
        assert markup.count('src="navigation.js"') == 1, page
        assert markup.count('href="navigation.css"') == 1, page
    if page.name != "index.html":
        assert "'" + page.name + "'" in menu, page
    Links().feed(page.read_text())


def data(name):
    return json.loads((Path("docs") / (name + ".json")).read_text())


patterns, projects = data("index")
search_entries = data("search")
assert Counter(r["group"] for r in search_entries) == {"Tools":191, "Experiments":17, "Techniques":18, "Research":69}
assert len({r["href"] for r in search_entries}) == len(search_entries)
target_text = {name:Path("docs", name).read_text() for name in ("handbook.html","fieldbook.html")}
for entry in search_entries:
    page, fragment = entry["href"].split("#",1)
    if entry["group"] == "Tools":
        assert page == "./" and fragment.startswith("software/table/desc?item=")
        assert unquote(fragment.split("=",1)[1]) == entry["title"]
        assert entry["title"] in {p["name"] for p in projects}
    elif entry["group"] == "Techniques":
        assert page == "results.html"
        assert (fragment,entry["title"]) in {(f"result-{r['id']}",r["name"]) for r in data("results")}
    else:
        assert f'id="{fragment}"' in target_text[page], entry
assert len({p["name"] for p in projects}) == 191
assert all(p["how_to_use"] and p["stack"] for p in projects)
activity = data("activity")
repos = {r["slug"]: r for r in activity["repositories"]}
assert len(repos) == len(activity["repositories"]) == 190
assert set(repos) == {r["slug"] for r in data("radar")["repos"]}
assert set(repos) == {r["github"].removeprefix("https://github.com/") for r in projects}
assert Counter(p["review"] for p in projects) == {"original":140, "supplement":31, "expansion":20}
assert all(
    p[k] for p in projects
    for k in ("author_team_and_steward", "openness", "license", "license_link",
              "cost", "services", "guide", "update_link", "follow_up", "claim", "impact", "result")
)
assert all(p["updated"].startswith("2026-") for p in projects)
kinds = ("release", "preview", "commit")
assert [sum(k in r for r in repos.values()) for k in kinds] == [17, 8, 44]
assert sum(any(k in r for k in kinds) for r in repos.values()) == 46
assert sum(p["form"] == "Library" and any(p[k+"_date"] for k in kinds) for p in projects) == 13
for p in projects:
    record = repos[p["github"].removeprefix("https://github.com/")]
    assert record["available"] and p["activity_available"] and p["checked_through"] == activity["end"]
    if p["form"] == "Library" and any(k in record for k in kinds):
        assert p["source_2027"] in [record[k]["url"] for k in kinds if k in record]
        assert p["change_2027"] and p["area_2027"] and p["check_2027"]
    for kind in kinds:
        event = record.get(kind, {})
        for field, key in (("date","time"), ("label","label"), ("url","url")):
            assert p[kind + "_" + field] == event.get(key,"")
        if event:
            assert activity["start"] <= event["time"] <= activity["end"]
            prefix = "https://github.com/" + record["canonical"]
            assert event["url"].startswith(prefix + ("/commit/" if kind == "commit" else "/releases/"))
with Path("docs/catalog.csv").open(newline="") as f:
    exported = list(csv.DictReader(f))
for p, row in zip(sorted(projects, key=lambda p:p["record"], reverse=True), exported, strict=True):
    for key, value in row.items():
        raw = str(p.get(key) or "")
        assert value == ("'" + raw if raw.lstrip().startswith(("=", "+", "-", "@")) else raw)

studies = data("research")
assert len(studies) == len({p["url"] for p in studies}) == 69
assert len(data("failures")) == 18
dates = [p.get("submitted", p["date"]) for p in studies]
assert dates == sorted(dates, reverse=True)
techniques = {int(p["id"]) for p in patterns}
assert {i for p in studies for i in p["topics"]} == techniques
research = Path("docs/results.html").read_text()
research = research.split('<section id="research" class="method">')[-1].split("</section>")[0]
for paper, detail in zip(studies, research.split("<details>")[1:], strict=True):
    assert paper["topics"] and paper["url"] in detail and paper["title"] in detail
    assert paper["authors"] in unescape(detail) and paper.get("submitted", paper["date"]) in detail
    assert paper["finding"] in unescape(detail) and paper["trial"] in unescape(detail)
    if paper.get("lab", "").startswith("brief.html#"):
        brief = unescape(Path("docs/brief.html").read_text())
        assert 'id="' + paper["lab"].split("#")[1] + '"' in brief
        for field in ("metric", "limit", "trial", "finding", "url", "demo", "dataset", "code"):
            if field in paper:
                assert paper[field] in brief
    if "code" in paper:
        assert paper["code"].startswith("https://github.com/") and paper["code"] in detail
    if paper.get("lab", "").startswith(("value.html", "workflows.html", "capacity.html", "guide.html", "bridge.html", "receipts.html", "crash.html")):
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
