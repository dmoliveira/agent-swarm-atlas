"""Replay tool admission experiments and retain per-workflow comparisons."""

import argparse
import csv
import json
import random
from collections import Counter

from analyze import compare
from capacity import (
    BASE,
    COSTS,
    IDS,
    LIMITS,
    PRIMARY,
    PROFILES,
    RULES,
    clustering,
    protocol,
    simulate,
)
from queues_report import p95
from workflow_report import score


def resources(jobs, log, profile, limit):
    plans = {}
    returns = Counter()
    busy = full = yielded = 0
    left = [j["work"] for j in jobs]
    previous = set()
    for t, line in enumerate(log, 1):
        busy -= returns[t]
        ongoing = set()
        for tag, k in zip(line[::2], line[1::2], strict=True):
            i = IDS.index(tag)
            if k == "P":
                plans[i] = t
            if k == "L":
                busy += 1
                returns[t + jobs[i]["wait"][profile] + 1] += 1
            if k == "X":
                left[i] -= 1
                if left[i]:
                    ongoing.add(i)
            if k == "H":
                ongoing.add(i)
        if busy == limit and len(plans) - sum(returns.values()) > sum(
            v == t for v in plans.values()
        ):
            full += 1
        if len(previous) == 5 and "L" in line[1::2]:
            yielded += 1
        previous = ongoing
    return plans, full, yielded


def contrast(a, b):
    deltas = [x - y for x, y in zip(a, b, strict=True)]
    rng = random.Random(4071)
    draws = sorted(sum(rng.choices(deltas, k=len(deltas))) for _ in range(10000))
    total = sum(deltas)
    return {
        "delta": total,
        "per_seed": deltas,
        "interval": [draws[249], draws[9749]],
        "leave_one_out": [total - x for x in deltas],
    }


def summarize(profile, limit, cost, rule, arm, base, stats):
    wins = {k for k, r in arm.items() if not r["tardy"]}
    before = {k for k, r in base.items() if not r["tardy"]}
    runs, full, yields, usage = stats
    return {
        "profile": profile,
        "limit": limit,
        "cost": cost,
        "rule": rule,
        "timely": len(wins),
        "gain_vs_pin": len(wins - before),
        "loss_vs_pin": len(before - wins),
        "p95_flow": p95([r["flow"] for r in arm.values()]),
        "p95_queue": p95([r["queue"] for r in arm.values()]),
        "total_late": sum(r["tardy"] for r in arm.values()),
        "setup": sum(r["restore"] for r in arm.values()),
        "turns": sum(r["turns"] for r in arm.values()),
        "extra_vs_pin": sum(
            r["turns"] > base[k]["turns"] and (k in wins or k not in before)
            for k, r in arm.items()
        ),
        "full_rounds": full,
        "run_rounds": runs,
        "occupied": usage,
        "utilization_pct": round(100 * usage / (limit * runs), 3),
        "yielded": yields if rule == "adaptive" and cost else 0,
    }


def build(folder, tool=None):
    spec = protocol()
    assert json.loads((BASE / "protocol.json").read_text()) == spec
    rows = []
    logs, paired, checks, details = {}, {}, {}, {}
    progress = folder == BASE
    for profile in PROFILES:
        usage = sum(
            1 + j["wait"][profile] for jobs in spec["assignments"] for j in jobs
        )
        for limit in LIMITS:
            if progress:
                print(profile, limit, flush=True)
            for cost in COSTS:
                groups, stats, counts = {}, {}, {}
                for rule in RULES:
                    key = f"{profile}/{limit}/{cost}/{rule}"
                    logs[key] = []
                    details[key] = []
                    arm = groups[rule] = {}
                    counts[rule] = []
                    full = yields = runs = 0
                    for seed, jobs in zip(
                        spec["seeds"], spec["assignments"], strict=True
                    ):
                        log = simulate(jobs, profile, limit, cost, rule)
                        logs[key].append(log)
                        plans, blocked, interrupt = resources(jobs, log, profile, limit)
                        full += blocked
                        yields += interrupt
                        runs += len(log)
                        vals = list(score(jobs, log))
                        counts[rule].append(sum(not r["tardy"] for r in vals))
                        details[key].append(
                            [
                                counts[rule][-1],
                                sum(r["restore"] for r in vals),
                                blocked,
                                len(log),
                            ]
                        )
                        for i, r in enumerate(vals):
                            r["queue"] = r["launch"] - plans[i] - 1
                            arm[f"{seed}-{i}"] = r
                    stats[rule] = (runs, full, yields, usage)
                for rule in RULES:
                    rows.append(
                        summarize(
                            profile,
                            limit,
                            cost,
                            rule,
                            groups[rule],
                            groups["pin"],
                            stats[rule],
                        )
                    )
                if [profile, limit, cost] == PRIMARY[:3]:
                    for other in ("pin", "guard"):
                        paired["adaptive vs " + other] = contrast(
                            counts["adaptive"], counts[other]
                        )
                    if tool:
                        for a, b in [
                            (rule, "pin") for rule in RULES if rule != "pin"
                        ] + [("adaptive", "guard")]:
                            checks[a + " vs " + b] = compare(groups[b], groups[a], tool)
    with (folder / "summary.csv").open("w") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    summary = {
        "rows": rows,
        "paired": paired,
        "details": details,
        "variation": {p: round(clustering(spec, p) / 840, 3) for p in PROFILES},
    }
    for name, body in [("traces", logs), ("summary", summary)]:
        (folder / (name + ".json")).write_text(
            json.dumps(body, separators=(",", ":")) + "\n"
        )
    if tool:
        (folder / "efficiency.json").write_text(json.dumps(checks, indent=2) + "\n")
    return summary, logs


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--tool")
    build(BASE, parser.parse_args().tool)
