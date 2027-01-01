"""Score packet traces and aggregate matched ticket outcomes across all assignments."""

import argparse
import csv
import json
from pathlib import Path

from analyze import compare
from queues import (
    BUDGETS,
    DATA,
    GAPS,
    POLICIES,
    PRIMARY,
    RECEIPT,
    SYMBOLS,
    WINDOWS,
    WORKERS,
    protocol,
    schedule,
    tickets,
)

BASE = Path(__file__).resolve().parents[1] / "docs/queues"


def score(jobs, trace):
    step = [0] * len(jobs)
    admit = {}
    costs = [0] * len(jobs)
    wait = [0] * len(jobs)
    finish = [None] * len(jobs)
    peak = 0
    queued = 0
    used = 0
    for tick, (entered, sent) in enumerate(trace, 1):
        for code in entered:
            i = SYMBOLS.index(code)
            assert i not in admit
            admit[i] = tick
            costs[i] = DATA if step[i] < len(jobs[i]["path"]) - 1 else RECEIPT
            queued += costs[i]
        peak = max(queued, peak)
        for code in sent:
            i = SYMBOLS.index(code)
            wait[i] += tick - admit.pop(i)
            step[i] += 1
            queued -= costs[i]
            used += costs[i]
            finish[i] = tick
    assert not admit and queued == 0
    results = []
    for i, j in enumerate(jobs):
        hops = 2 * (len(j["path"]) - 1)
        flow = finish[i] - j["release"] + 1
        assert step[i] == hops and flow >= hops + wait[i]
        results.append(
            {
                "source": j["path"][0],
                "urgent": j["urgent"],
                "flow": flow,
                "slowdown": flow / hops,
                "before": flow - hops - wait[i],
                "after": wait[i],
                "turns": hops,
                "outcome": "pass" if finish[i] <= j["deadline"] else "wrong",
                "seconds": None,
                "trace": [],
            }
        )
    return results, peak, used


def p95(values):
    return sorted(values)[(95 * len(values) - 1) // 100]


def summarize(gap, budget, policy, window, group, anchor, eager, peak, used, rounds):
    successes = {k for k, v in group.items() if v["outcome"] == "pass"}
    ref = {k for k, v in anchor.items() if v["outcome"] == "pass"}
    same = {k for k, v in eager.items() if v["outcome"] == "pass"}
    counts = {w: sum(group[k]["source"] == w for k in successes) for w in WORKERS}
    urgent = sum(group[k]["urgent"] for k in successes)
    return {
        "gap": gap,
        "budget": budget,
        "policy": policy,
        "window": window,
        "tickets": len(group),
        "on_time": len(successes),
        "urgent": urgent,
        "routine": len(successes) - urgent,
        "gain": len(successes - ref),
        "loss": len(ref - successes),
        "window_gain": len(successes - same),
        "window_loss": len(same - successes),
        "p95_flow": p95([v["flow"] for v in group.values()]),
        "p95_slowdown": round(p95([v["slowdown"] for v in group.values()]), 3),
        "min_sender": min(counts.values()),
        "max_sender": max(counts.values()),
        "before": sum(v["before"] for v in group.values()),
        "after": sum(v["after"] for v in group.values()),
        "peak": peak,
        "bytes": used,
        "rounds": rounds,
        "utilization": round(100 * used / (budget * rounds), 2),
        "extra_turn_trials": sum(
            v["turns"] > anchor[k]["turns"] and (k in successes or k not in ref)
            for k, v in group.items()
        ),
    }


def build(folder, tool=None):
    spec = protocol()
    assert spec == json.loads((BASE / "protocol.json").read_text())
    traces = {}
    rows = []
    paired = {}
    for gap in GAPS:
        jobs = [tickets(batch, gap) for batch in spec["workloads"]]
        for budget in BUDGETS:
            groups = {}
            for policy in POLICIES:
                for window in WINDOWS:
                    key = f"{gap}/{budget}/{policy}/{window}"
                    traces[key] = []
                    group = {}
                    peak = used = rounds = 0
                    for trial, batch in enumerate(jobs):
                        trace = schedule(batch, budget, policy, window)
                        results, depth, traffic = score(batch, trace)
                        traces[key].append(" ".join(a + ":" + b for a, b in trace))
                        group.update({f"{trial}-{i}": v for i, v in enumerate(results)})
                        peak = max(peak, depth)
                        used += traffic
                        rounds += len(trace)
                    groups[policy, window] = group
                    anchor = groups["fifo", 0]
                    eager = groups[policy, 0]
                    rows.append(
                        summarize(
                            gap,
                            budget,
                            policy,
                            window,
                            group,
                            anchor,
                            eager,
                            peak,
                            used,
                            rounds,
                        )
                    )
                    if tool and [gap, budget] == PRIMARY:
                        if group is not anchor:
                            paired[key + " vs fifo/0"] = compare(anchor, group, tool)
                        if window == 1 and eager is not anchor:
                            paired[key + " vs " + policy + "/0"] = compare(
                                eager, group, tool
                            )
    with (folder / "summary.csv").open("w") as f:
        out = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        out.writeheader()
        out.writerows(rows)
    data = {"summary": rows, "traces": traces}
    (folder / "traces.json").write_text(json.dumps(data, separators=(",", ":")) + "\n")
    if tool:
        (folder / "efficiency.json").write_text(json.dumps(paired, indent=2) + "\n")
    return data


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--tool")
    build(BASE, parser.parse_args().tool)
