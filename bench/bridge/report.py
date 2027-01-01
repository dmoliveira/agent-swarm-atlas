"""Summarize a loopback capture without requiring either SDK."""

import argparse
import csv
import json
import math
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from analyze import compare

ROOT = Path(__file__).resolve().parents[2] / "docs/bridge"
POLICIES = ["always", "reuse", "four", "retry"]


def matched(data, policy, move):
    rows = {}
    for row in data:
        if row["policy"] != policy or (move is not None and bool(row["move"]) != move):
            continue
        events = row["events"]
        rows[row["id"]] = {
            "outcome": "pass"
            if row["reply"] == "ack " + row["id"] and row["executed"] == [row["id"]]
            else "wrong",
            "seconds": row["ms"] / 1000,
            "trace": [],
            "turns": len(events) - events.count("card"),
            "cards": events.count("card"),
            "rejections": events.count("410"),
            "ms": row["ms"],
            "duplicates": max(0, len(row["executed"]) - 1),
        }
    return rows


def summary(group, k, arm, base):
    ok = {i for i, x in arm.items() if x["outcome"] == "pass"}
    ref = {i for i, x in base.items() if x["outcome"] == "pass"}
    times = sorted(x["ms"] for x in arm.values())

    def total(field):
        return sum(r[field] for r in arm.values())

    return {
        "group": group,
        "policy": k,
        "tickets": len(arm),
        "received": len(ok),
        "gain": len(ok - ref),
        "loss": len(ref - ok),
        "discoveries": total("cards"),
        "sends": total("turns"),
        "http": total("cards") + total("turns"),
        "rejected": total("rejections"),
        "duplicate_executions": total("duplicates"),
        "extra_turns_equal_or_better": sum(
            r["turns"] > base[i]["turns"] and (i in ok or i not in ref)
            for i, r in arm.items()
        ),
        "p50_ms": round(statistics.median(times), 3),
        "p95_ms": times[math.ceil(0.95 * len(times)) - 1],
    }


def report(source, dest, tool=None):
    data = json.loads(source.read_text())
    rows = data["records"]
    results = []
    checks = {}
    for group, move in [("moving", True), ("fixed", False)]:
        arms = {k: matched(rows, k, move) for k in POLICIES}
        results.extend(
            summary(group, k, arm, arms["always"]) for k, arm in arms.items()
        )
        if tool:
            for a, b in [
                ("always", "reuse"),
                ("always", "four"),
                ("always", "retry"),
                ("reuse", "retry"),
            ]:
                checks[group + " " + b + " vs " + a] = compare(arms[a], arms[b], tool)
    with (dest / "summary.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=results[0], lineterminator="\n")
        w.writeheader()
        w.writerows(results)
    (dest / "summary.json").write_text(
        json.dumps({"environment": data["environment"], "rows": results}, indent=2)
        + "\n"
    )
    if tool:
        (dest / "efficiency.json").write_text(json.dumps(checks, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--tool")
    parser.add_argument("--source", type=Path, default=ROOT / "requests.json")
    parser.add_argument("--out", type=Path, default=ROOT)
    args = parser.parse_args()
    report(args.source, args.out, args.tool)
