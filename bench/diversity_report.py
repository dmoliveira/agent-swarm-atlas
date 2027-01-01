"""Derive paired statistics from the frozen experiment, with no inference."""

import argparse
import csv
import json
import re
import shutil
import statistics
from collections import defaultdict
from functools import cache
from pathlib import Path

from analyze import compare as host_compare
from diversity import ARMS, HOLDOUT, PROBES, TASKS, decisions, manifest, plan, query

BASE = Path(__file__).resolve().parents[1] / "docs"


def records(path):
    return [json.loads(s) for s in path.read_text().splitlines()]


@cache
def target(task, i):
    return query(TASKS[task][2], HOLDOUT[i])


@cache
def score(task, sql):
    return tuple(query(sql, case) == target(task, i) for i, case in enumerate(HOLDOUT))


def key(row):
    return row["task"] + "-" + str(row["repeat"])


def pools(folder):
    assert json.loads((folder / "protocol.json").read_text()) == json.loads(
        json.dumps(manifest())
    )
    larger = records(BASE / "experiments/model3.jsonl")
    big = {key(r): r["trace"][0] for r in larger}
    assert len(big) == len(larger) == 24
    fresh = records(folder / "batches.jsonl")
    assert [(r["arm"], r["task"], r["repeat"]) for r in fresh] == plan()
    for r in fresh:
        tr = r["trace"]
        assert [t["seed"] for t in tr] == [
            1000 + 10 * r["repeat"] + j for j in range(4)
        ]
        assert r["seconds"] > 0 and all(t["input"] > 0 and t["output"] >= 0 for t in tr)
        yield r
        if r["arm"] == "plain":
            b = big[key(r)]
            assert b["seed"] == tr[0]["seed"]
            for arm, ts in [
                ("mixed", [b, *tr[1:]]),
                ("solo15", tr[:1]),
                ("solo3", [b]),
            ]:
                yield dict(r, arm=arm, trace=ts, seconds=None)


def first_miss(task, sql, checks):
    if all(checks):
        return None
    i = checks.index(False)
    return {"index": i, "expected": target(task, i), "actual": query(sql, HOLDOUT[i])}


def evaluate(r):
    ts = r["trace"]
    selected, verified, probes = decisions(r["task"], ts)
    marks = [score(r["task"], t["sql"]) for t in ts]
    return dict(
        r,
        selected=selected,
        verified=verified,
        probes=probes,
        marks=[sum(checks) for checks in marks],
        misses=[
            first_miss(r["task"], t["sql"], checks)
            for t, checks in zip(ts, marks, strict=True)
        ],
        available=any(map(all, marks)),
        turns=len(ts),
        tokens=sum(t["input"] + t["output"] for t in ts),
    )


def chosen(r, method):
    return r["marks"][r[method]] == len(HOLDOUT)


def paired(group, method):
    return {
        k: dict(r, outcome="pass" if chosen(r, method) else "wrong")
        for k, r in group.items()
    }


def compare(a, b, tool):
    # The host evaluator requires the same measurement fields on both sides.
    if any(row["seconds"] is None for group in (a, b) for row in group.values()):
        for group in (a, b):
            for row in group.values():
                row["seconds"] = None
    return host_compare(a, b, tool)


def stats(group, method, base):
    times = [1000 * r["seconds"] for r in group.values() if r["seconds"] is not None]
    wins = {k for k, r in group.items() if chosen(r, method)}
    ref = {k for k, r in base.items() if chosen(r, "selected")}
    votes = {k for k, r in group.items() if chosen(r, "selected")}
    return {
        "attempts": len(group),
        "passes": len(wins),
        "tickets": len({group[k]["task"] for k in wins}),
        "available": sum(r["available"] for r in group.values()),
        "gained": len(wins - ref),
        "lost": len(ref - wins),
        "fixed": len(wins - votes),
        "broke": len(votes - wins),
        "extra_turn_trials": sum(
            r["turns"] > base[k]["turns"] and ((k in wins) >= (k in ref))
            for k, r in group.items()
        ),
        "turns": sum(r["turns"] for r in group.values()),
        "tokens": sum(r["tokens"] for r in group.values()),
        "probe_queries": sum(r["turns"] * len(PROBES) for r in group.values())
        if method == "verified"
        else 0,
        "p50_ms": round(statistics.median(times), 2) if times else None,
        "p95_ms": round(sorted(times)[22], 2) if times else None,
    }


def build(folder, tool=None):
    groups = defaultdict(dict)
    for r in pools(folder):
        groups[r["arm"]][key(r)] = evaluate(r)
    base = groups["plain"]
    assert len(base) == 24
    table = []
    reports = {}
    for arm in (*ARMS, "mixed", "solo15", "solo3"):
        g = groups[arm]
        assert g.keys() == base.keys()
        for method in (
            ["selected", "verified"] if arm not in ("solo15", "solo3") else ["selected"]
        ):
            table.append({"arm": arm, "method": method, **stats(g, method, base)})
            if tool and (arm, method) != ("plain", "selected"):
                reports[arm + "/" + method] = compare(
                    paired(base, "selected"), paired(g, method), tool
                )
            if tool and method == "verified" and arm != "plain":
                reports[arm + "/within"] = compare(
                    paired(g, "selected"), paired(g, method), tool
                )
        if tool and arm in (*ARMS, "mixed"):
            reports[arm + "/vs-solo"] = compare(
                paired(groups["solo15"], "selected"), paired(g, "selected"), tool
            )
    if tool:
        (folder / "efficiency.json").write_text(json.dumps(reports, indent=2) + "\n")
    with (folder / "summary.csv").open("w") as f:
        writer = csv.DictWriter(f, fieldnames=list(table[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(table)
    cases = {
        name: {
            k: {
                field: r[field]
                for field in (
                    "task",
                    "repeat",
                    "selected",
                    "verified",
                    "marks",
                    "misses",
                    "probes",
                    "tokens",
                    "available",
                )
            }
            for k, r in rows.items()
        }
        for name, rows in groups.items()
    }
    (folder / "analysis.json").write_text(
        json.dumps({"table": table, "cases": cases}, separators=(",", ":")) + "\n"
    )
    return table


def preview(folder, destination, include_efficiency=False):
    """Make a self-contained local comparison. Keep unrelated raw files outside the site."""
    if destination.exists():
        raise FileExistsError("Choose a fresh preview directory")
    shutil.copytree(BASE, destination, ignore=shutil.ignore_patterns("diversity"))
    data = destination / "diversity"
    data.mkdir()
    for name in ("protocol.json", "batches.jsonl", "summary.csv", "analysis.json"):
        shutil.copyfile(folder / name, data / name)
    page = destination / "diversity.html"
    html = page.read_text()
    html = re.sub(
        r'<section id="observed">.*?</section>|<p id="timingNote".*?</p>',
        "",
        html,
        flags=re.DOTALL,
    )
    if include_efficiency:
        shutil.copyfile(folder / "efficiency.json", data / "efficiency.json")
    else:
        html = html.replace('<a href="diversity/efficiency.json">Paired checks</a>', "")
    page.write_text(
        html.replace(
            "<main>",
            "<main><p><b>Local comparison</b> · Your batches are paired with the published 3B replies. Other pages show the original Atlas results.</p>",
        )
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--dir", type=Path, default=BASE / "diversity")
    parser.add_argument("--tool")
    parser.add_argument("--preview", type=Path)
    args = parser.parse_args()
    build(args.dir, args.tool)
    if args.preview:
        preview(args.dir, args.preview, bool(args.tool))
