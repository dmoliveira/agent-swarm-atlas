"""Replay the frozen dispatch study and generate paired summaries."""

import argparse
import csv
import json
from pathlib import Path

from analyze import compare
from dispatch import CAPS, GAPS, POLICIES, PRIMARY, assignments, protocol, schedule
from queues_report import p95

BASE = Path(__file__).resolve().parents[1] / "docs/dispatch"


def score(jobs, trace):
    times = [[] for j in jobs]
    for tick, group in enumerate(trace["sent"], 1):
        for i in group:
            times[i].append(tick)
    result = []
    for j, hits in zip(jobs, times, strict=True):
        assert len(hits) == 2 * (len(j["path"]) - 1)
        start = j["release"]
        gap = max(
            t - prev - 1 for t, prev in zip(hits, [start - 1, *hits[:-1]], strict=True)
        )
        flow = hits[-1] - start + 1
        result.append(
            {
                "finish": hits[-1],
                "flow": flow,
                "gap": gap,
                "tardy": max(0, hits[-1] - j["deadline"]),
                "urgent": j["urgent"],
                "turns": len(hits),
                "seconds": None,
                "trace": [],
                "outcome": "pass" if hits[-1] <= j["deadline"] else "wrong",
            }
        )
    return result


def wins(g):
    return {k for k, v in g.items() if v["outcome"] == "pass"}


def summarize(arrival, profile, policy, groups, logs):
    g = groups[policy]
    ok = wins(g)
    fixed = max(["safe_due", "safe_size"], key=lambda p: len(wins(groups[p])))
    gaps = [v["gap"] for v in g.values()]
    misses = [v["tardy"] for v in g.values() if v["tardy"]]
    urgent = sum(g[k]["urgent"] for k in ok)
    row = {
        "arrival": arrival,
        "capacity": profile,
        "policy": policy,
        "tickets": len(g),
        "on_time": len(ok),
        "urgent": urgent,
        "routine": len(ok) - urgent,
        "best_fixed": fixed,
    }
    for ref, tag in [("deadline", "deadline"), ("auto", "auto"), (fixed, "fixed")]:
        other = wins(groups[ref])
        row[tag + "_gain"] = len(ok - other)
        row[tag + "_loss"] = len(other - ok)
    row.update(
        {
            "long_gaps": sum(x > 12 for x in gaps),
            "worst_gap": max(gaps),
            "p95_flow": p95([v["flow"] for v in g.values()]),
            "p95_slowdown": round(p95([v["flow"] / v["turns"] for v in g.values()]), 3),
            "p95_late": p95(misses) if misses else None,
            "max_late": max(misses, default=0),
            "total_late": sum(misses),
            "backlog32": sum(
                v["finish"] > 32 and v["finish"] - v["flow"] < 32 for v in g.values()
            ),
            "backlog64": sum(
                v["finish"] > 64 and v["finish"] - v["flow"] < 64 for v in g.values()
            ),
            "backlog96": sum(v["finish"] > 96 for v in g.values()),
            "drain": sum(max(0, len(t["sent"]) - 96) for t in logs),
            "max_drain": max(max(0, len(t["sent"]) - 96) for t in logs),
            "promotions": sum(len(t["assists"]) for t in logs),
            "short_rounds": sum(t["modes"].count("S") for t in logs),
            "due_rounds": sum(t["modes"].count("D") for t in logs),
            "extra_turn_trials": sum(
                v["turns"] > groups["deadline"][k]["turns"]
                and (
                    v["outcome"] == "pass"
                    or groups["deadline"][k]["outcome"] == "wrong"
                )
                for k, v in g.items()
            ),
        }
    )
    return row


def build(folder, tool=None):
    spec = protocol()
    assert json.loads((BASE / "protocol.json").read_text()) == spec
    rows = []
    logs = {}
    paired = {}
    for arrival in GAPS:
        trials = assignments(spec, arrival)
        for profile in CAPS:
            group = {}
            for policy in POLICIES:
                key = f"{arrival}/{profile}/{policy}"
                logs[key] = []
                group[policy] = {}
                for batch, jobs in enumerate(trials):
                    log = schedule(jobs, spec["capacities"][profile], policy)
                    logs[key].append(log)
                    for i, v in enumerate(score(jobs, log)):
                        group[policy][f"{batch}-{i}"] = v
            for policy in POLICIES:
                key = f"{arrival}/{profile}/{policy}"
                rows.append(summarize(arrival, profile, policy, group, logs[key]))
            if tool and [arrival, profile] == PRIMARY[:2]:
                for name in POLICIES:
                    if name != "deadline":
                        paired[name + " vs deadline"] = compare(
                            group["deadline"], group[name], tool
                        )
                for ref in ["safe_due", "safe_size", "auto"]:
                    paired[PRIMARY[2] + " vs " + ref] = compare(
                        group[ref], group[PRIMARY[2]], tool
                    )
    with (folder / "summary.csv").open("w") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    data = {"summary": rows, "logs": logs}
    (folder / "traces.json").write_text(json.dumps(data, separators=(",", ":")) + "\n")
    if tool:
        (folder / "efficiency.json").write_text(json.dumps(paired, indent=2) + "\n")
    return data


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--tool")
    build(BASE, parser.parse_args().tool)
