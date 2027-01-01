"""Summarize the frozen fork/join workflows and measure paired forecast errors."""

import argparse
import csv
import json
import random
from itertools import pairwise

from analyze import compare
from queues_report import p95
from workflows import (
    BASE,
    COSTS,
    IDS,
    POLICIES,
    PRIMARY,
    PROFILES,
    means,
    protocol,
    simulate,
)


def score(jobs, log):
    actions = [{k: [] for k in "PLRXHJ"} for j in jobs]
    for t, picks in enumerate(log, 1):
        for name, stage in zip(picks[::2], picks[1::2], strict=True):
            actions[IDS.index(name)][stage].append(t)
    for j, act in zip(jobs, actions, strict=True):
        end = act["J"][0]
        turns = act["X"]
        last = act["R"][0] - turns[-1]
        yield {
            "outcome": "pass" if end <= j["due"] else "wrong",
            "trace": [],
            "seconds": None,
            "turns": sum(map(len, act.values())),
            "short": j["due"] - j["release"] == 17,
            "flow": end - j["release"] + 1,
            "tardy": max(0, end - j["due"]),
            "last": last,
            "launch": act["L"][0],
            "read": act["R"][0],
            "join_wait": end - max(act["R"][0], turns[-1]) - 1,
            "restore": len(act["H"]),
            "pauses": sum(b > a + 1 for a, b in pairwise(turns)),
        }


def errors(jobs, results, profile):
    # Shadow predictions on identical launches, never feeding back into scheduling.
    calls = [
        (r["launch"], j["wait"][profile]) for r, j in zip(results, jobs, strict=True)
    ]
    for t, actual in calls:
        seen = [w for start, w in calls if start + w < t]
        ages = {
            i: t - start - 1
            for i, (start, w) in enumerate(calls)
            if start < t <= start + w
        }
        a, b = means(len(seen), sum(seen), ages)
        yield [a - actual, b - actual]


def summary(profile, cost, policy, group, ref):
    hits = {k for k, j in group.items() if j["outcome"] == "pass"}
    hit0 = {k for k, j in ref.items() if j["outcome"] == "pass"}
    rows = group.values()
    short = sum(group[k]["short"] for k in hits)
    return {
        "profile": profile,
        "cost": cost,
        "policy": policy,
        "jobs": len(group),
        "timely": len(hits),
        "short": short,
        "long": len(hits) - short,
        "gain_vs_done": len(hits - hit0),
        "loss_vs_done": len(hit0 - hits),
        "p95_flow": p95([j["flow"] for j in rows]),
        "p95_branch_gap": p95([abs(j["last"]) for j in rows]),
        "tool_last": sum(j["last"] > 0 for j in rows),
        "analysis_last": sum(j["last"] < 0 for j in rows),
        "tie": sum(j["last"] == 0 for j in rows),
        "total_late": sum(j["tardy"] for j in rows),
        "total_join_wait": sum(j["join_wait"] for j in rows),
        "interruptions": sum(j["pauses"] for j in rows),
        "setup": sum(j["restore"] for j in rows),
        "turns": sum(j["turns"] for j in rows),
        "extra_at_equal_or_better": sum(
            j["turns"] > ref[k]["turns"] and (k in hits or k not in hit0)
            for k, j in group.items()
        ),
    }


def interval(diffs):
    rng = random.Random(3971)
    draws = sorted(sum(rng.choices(diffs, k=len(diffs))) for _ in range(10000))
    return {"net": sum(diffs), "per_seed": diffs, "interval": [draws[249], draws[9749]]}


def build(folder, tool=None):
    spec = protocol()
    assert spec == json.loads((BASE / "protocol.json").read_text())
    logs, paired, checks, forecasts = {}, {}, {}, {}
    rows = []
    for profile in PROFILES:
        for cost in COSTS:
            groups = {}
            hits = {}
            shadow = []
            for rule in POLICIES:
                runs = logs[f"{profile}/{cost}/{rule}"] = []
                group = groups[rule] = {}
                hits[rule] = []
                for seed, jobs in zip(spec["seeds"], spec["assignments"], strict=True):
                    trace = simulate(jobs, profile, cost, rule)
                    runs.append(trace)
                    values = list(score(jobs, trace))
                    hits[rule].append(sum(v["outcome"] == "pass" for v in values))
                    group.update({f"{seed}-{i}": r for i, r in enumerate(values)})
                    if rule == "done":
                        shadow.extend(errors(jobs, values, profile))
            for rule in POLICIES:
                rows.append(summary(profile, cost, rule, groups[rule], groups["done"]))
            forecasts[f"{profile}/{cost}"] = {
                "done_abs": sum(abs(a) for a, b in shadow),
                "live_abs": sum(abs(b) for a, b in shadow),
                "done_signed": sum(a for a, b in shadow),
                "live_signed": sum(b for a, b in shadow),
                "better": sum(abs(b) < abs(a) for a, b in shadow),
                "worse": sum(abs(b) > abs(a) for a, b in shadow),
                "calls": len(shadow),
            }
            if [profile, cost] == PRIMARY[:2]:
                for a, b in [("live", "done"), ("pin", "live")]:
                    paired[a + " vs " + b] = interval(
                        [x - y for x, y in zip(hits[a], hits[b], strict=True)]
                    )
                if tool:
                    for a, b in [(r, "done") for r in POLICIES if r != "done"] + [
                        ("pin", "live")
                    ]:
                        checks[a + " vs " + b] = compare(groups[b], groups[a], tool)
    with (folder / "summary.csv").open("w") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    result = {"summary": rows, "paired": paired, "forecast": forecasts, "logs": logs}
    (folder / "traces.json").write_text(
        json.dumps(result, separators=(",", ":")) + "\n"
    )
    if tool:
        (folder / "efficiency.json").write_text(json.dumps(checks, indent=2) + "\n")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--tool")
    build(BASE, parser.parse_args().tool)
