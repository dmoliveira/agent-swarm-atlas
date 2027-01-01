"""Publish all action logs and summaries for the frozen job-scheduling experiment."""

import argparse
import csv
import json
import random
from pathlib import Path
from statistics import median

from analyze import compare
from queues_report import p95
from value import ESTIMATES, PRIMARY, RULES, SLOTS, forecast, protocol, simulate

BASE = Path(__file__).resolve().parents[1] / "docs/value"


def points(job, end, weight=4, grace=12):
    late = max(0, end - job["due"])
    return (weight if job["high"] else 1) * max(0, grace - late)


def score(jobs, log):
    receipts = [[] for job in jobs]
    for tick, group in enumerate(log, 1):
        for i in group:
            receipts[i].append(tick)
    out = []
    for job, ticks in zip(jobs, receipts, strict=True):
        assert len(ticks) == job["work"]
        start = job["start"]
        end = ticks[-1]
        out.append(
            {
                "outcome": "pass" if end <= job["due"] else "wrong",
                "trace": [],
                "seconds": None,
                "turns": len(ticks),
                "last_group": start > 80,
                "high": job["high"],
                "gap": max(
                    t - u - 1
                    for t, u in zip(ticks, [start - 1, *ticks[:-1]], strict=True)
                ),
                "flow": end - start + 1,
                "finish": end,
                "late": max(0, end - job["due"]),
                "credit": points(job, end),
                "remaining": sum(t > 120 for t in ticks),
            }
        )
    return out


def wins(g):
    return {k for k, v in g.items() if not v["late"]}


def aggregate(estimate, supply, rule, group, reference, recovery):
    on_time = wins(group)
    baseline = wins(reference)
    records = list(group.values())
    high = sum(group[k]["high"] for k in on_time)
    units = sum(j["credit"] for j in records)
    premium = sum(j["credit"] for j in records if j["high"])
    return {
        "estimate": estimate,
        "capacity": supply,
        "policy": rule,
        "jobs": len(records),
        "points": round(units / 12, 3),
        "points_twelfths": units,
        "high_points": round(premium / 12, 3),
        "standard_points": round((units - premium) / 12, 3),
        "on_time": len(on_time),
        "high_on_time": high,
        "standard_on_time": len(on_time) - high,
        "final_group_on_time": sum(group[k]["last_group"] for k in on_time),
        "gain_vs_value": len(on_time - baseline),
        "loss_vs_value": len(baseline - on_time),
        "zero_credit": sum(not j["credit"] for j in records),
        "p95_flow": p95([j["flow"] for j in records]),
        "worst_gap": max(j["gap"] for j in records),
        "total_late": sum(j["late"] for j in records),
        "unfinished_120": sum(j["finish"] > 120 for j in records),
        "turns_left_120": sum(j["remaining"] for j in records),
        "median_clear": median(recovery),
        "max_clear": max(recovery),
        "turns": sum(j["turns"] for j in records),
        "extra_turn_trials": sum(
            v["turns"] > reference[k]["turns"] and (k in on_time or k not in baseline)
            for k, v in group.items()
        ),
    }


def paired(deltas):
    rng = random.Random(3871)
    draws = sorted(sum(rng.choices(deltas, k=len(deltas))) for _ in range(10000))
    return {
        "delta_twelfths_by_assignment": deltas,
        "points_delta": round(sum(deltas) / 12, 3),
        "interval_95": [round(draws[i] / 12, 3) for i in (249, 9749)],
        "better": sum(x > 0 for x in deltas),
        "tied": deltas.count(0),
        "worse": sum(x < 0 for x in deltas),
    }


def build(folder, tool=None):
    spec = json.loads((BASE / "protocol.json").read_text())
    assert spec == protocol()
    rows, logs, contrasts, matched = [], {}, {}, {}
    for estimate in ESTIMATES:
        for supply, slots in SLOTS.items():
            tests, credits, clear = {}, {}, {}
            for rule in RULES:
                key = f"{estimate}/{supply}/{rule}"
                logs[key] = []
                tests[rule] = {}
                credits[rule] = []
                clear[rule] = []
                for seed, jobs in zip(spec["seeds"], spec["assignments"], strict=True):
                    trace = simulate(
                        jobs, [forecast(j, estimate) for j in jobs], slots, rule
                    )
                    logs[key].append(trace)
                    records = score(jobs, trace)
                    credits[rule].append(sum(x["credit"] for x in records))
                    clear[rule].append(
                        max(
                            0,
                            max(x["finish"] for x in records if not x["last_group"])
                            - 80,
                        )
                    )
                    tests[rule].update(
                        {f"{seed}-{i}": v for i, v in enumerate(records)}
                    )
            for rule in RULES:
                rows.append(
                    aggregate(
                        estimate, supply, rule, tests[rule], tests["value"], clear[rule]
                    )
                )
            if [estimate, supply] == PRIMARY[:2]:
                for a, b in [("correct", "value"), ("reserve", "correct")]:
                    contrasts[f"{a} vs {b}"] = paired(
                        [x - y for x, y in zip(credits[a], credits[b], strict=True)]
                    )
                if tool:
                    refs = [(rule, "value") for rule in RULES if rule != "value"]
                    for a, b in refs + [("reserve", "correct")]:
                        matched[f"{a} vs {b}"] = compare(tests[b], tests[a], tool)
    with (folder / "summary.csv").open("w") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    data = {"summary": rows, "contrasts": contrasts, "logs": logs}
    (folder / "traces.json").write_text(json.dumps(data, separators=(",", ":")) + "\n")
    if tool:
        (folder / "efficiency.json").write_text(json.dumps(matched, indent=2) + "\n")
    return data


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--tool")
    build(BASE, parser.parse_args().tool)
