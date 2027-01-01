"""Recheck every decision and export summaries from the immutable SQL predictions."""

import argparse
import csv
import json
import math
import statistics
from collections import defaultdict
from pathlib import Path

from analyze import compare
from repairs import TASKS, grade, prompt, vote


def read(file):
    groups = defaultdict(dict)
    for line in file.read_text().splitlines():
        r = json.loads(line)
        n = r["width"]
        ts = r["trace"]
        assert n == len(ts) == r["turns"] and 1 <= n <= 4
        assert r["seconds"] > 0 and r["tokens"] == sum(
            t["input"] + t["output"] for t in ts
        )
        assert [t["seed"] for t in ts] == [
            1000 + 10 * r["repeat"] + i for i in range(n)
        ]
        assert vote(ts) == r["selected"]
        assert grade(r["task"], ts[r["selected"]]["sql"]) == r["checks"]
        assert r["outcome"] == ("pass" if all(r["checks"]) else "wrong")
        g = groups[(r["model"], r["arm"], n)]
        key = r["task"] + "-" + str(r["repeat"])
        assert key not in g
        g[key] = r
    return groups


def report(folder, name, files, tool=None, *, extended=False):
    groups = {}
    for f in files:
        data = read(folder / f)
        assert not groups.keys() & data.keys()
        groups.update(data)
    assert groups
    if extended:
        from selection import extra

        for group in groups.values():
            for r in group.values():
                r["checks"].append(extra(r["task"], r["trace"][r["selected"]]["sql"]))
                r["outcome"] = "pass" if all(r["checks"]) else "wrong"
    ref = groups[min(groups)]
    assert set(ref) == {f"{task}-{i}" for task in TASKS for i in range(3)}
    out = []
    reports = {}
    for (model, arm, n), g in sorted(groups.items()):
        assert g.keys() == ref.keys()
        times = sorted(r["seconds"] * 1000 for r in g.values())

        def ok(r):
            return r["outcome"] == "pass"

        def count(fn, g=g):
            return sum(fn(ref[k], r) for k, r in g.items())

        stats = dict(
            model=model,
            arm=arm,
            width=n,
            trials=len(g),
            passed=sum(map(ok, g.values())),
            solved=len({r["task"] for r in g.values() if ok(r)}),
            sample_only=sum(r["checks"][0] and not ok(r) for r in g.values()),
            unseen=sum(sum(r["checks"][1:]) for r in g.values()),
            reliable=sum(all(ok(g[f"{task}-{i}"]) for i in range(3)) for task in TASKS),
            gained=count(lambda a, b: not ok(a) and ok(b)),
            lost=count(lambda a, b: ok(a) and not ok(b)),
            extra_turns=count(lambda a, b: b["turns"] > a["turns"] and ok(b) >= ok(a)),
            p50_ms=round(statistics.median(times), 2),
            p95_ms=round(times[math.ceil(len(times) * 0.95) - 1], 2),
            **{
                field: sum(t[field] for r in g.values() for t in r["trace"])
                for field in ["input", "output"]
            },
        )
        out.append(stats)
        if tool and g is not ref:
            reports[f"{model}/{arm}/{n}"] = compare(ref, g, tool)
    with (folder / f"{name}.csv").open("w") as f:
        writer = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(out)
    if tool:
        (folder / f"{name}-efficiency.json").write_text(
            json.dumps(reports, indent=2) + "\n"
        )
    (folder / "tasks.json").write_text(
        json.dumps(
            {
                k: {"issue": v[0], "bug": v[1], "reference": v[2], "prompt": prompt(k)}
                for k, v in TASKS.items()
            },
            indent=2,
        )
        + "\n"
    )
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--dir", type=Path, default=Path("docs/experiments"))
    parser.add_argument("--tool")
    args = parser.parse_args()
    for name, files in [
        ("models", ["model15.jsonl", "model3.jsonl"]),
        ("race", ["race.jsonl"]),
    ]:
        if all((args.dir / f).is_file() for f in files):
            print(name, len(report(args.dir, name, files, args.tool)), "groups")
