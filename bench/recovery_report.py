"""Score frozen transport traces at several deadlines without regenerating messages."""

import argparse
import csv
import json
from pathlib import Path

from analyze import compare
from recovery import (
    CAPS,
    FORMATS,
    LIMITS,
    POLICIES,
    PRIMARY,
    RESERVES,
    SCENARIOS,
    allocate,
    payload,
    protocol,
    simulate,
)

BASE = Path(__file__).resolve().parents[1] / "docs/recovery"
EXPECTED = [6, 6, 4]


def metrics(events, limit):
    subset = [e for e in events if e[0] <= limit]
    arrivals = sum(e[4] == "delivered" for e in subset)
    return {
        "delivered": int(arrivals > 0),
        "duplicates": max(0, arrivals - 1),
        "confirmed": int(any(e[4] == "confirmed" for e in subset)),
        "blocked": sum(e[4] == "blocked" for e in subset),
        "bytes": sum(e[5] for e in subset),
        "turns": len({e[0] for e in subset if e[5]}),
    }


def decisions(group, valid):
    return {
        f"{case}-{held}": {
            "turns": row["turns"],
            "seconds": None,
            "trace": [],
            "outcome": "pass" if row["confirmed"] and ok else "wrong",
        }
        for case, row in group.items()
        for held, ok in zip(RESERVES, valid, strict=True)
    }


def build(folder, tool=None):
    spec = protocol()
    assert spec == json.loads((BASE / "protocol.json").read_text())
    outcomes = {fmt: [allocate(payload(fmt, h)) for h in RESERVES] for fmt in FORMATS}
    rows = []
    pairs = {}
    index = {}
    unique = []
    lookup = {}
    for mode, cases in SCENARIOS.items():
        for cap in CAPS:
            for fmt in FORMATS:
                valid = [a == b for a, b in zip(outcomes[fmt], EXPECTED, strict=True)]
                for policy in POLICIES:
                    key = f"{mode}/{cap}/{fmt}/{policy}"
                    traces = [
                        simulate(k, policy, fmt, cap, mode == "lost") for k in cases
                    ]
                    index[key] = []
                    for events in traces:
                        fingerprint = tuple(map(tuple, events))
                        if fingerprint not in lookup:
                            lookup[fingerprint] = len(unique)
                            unique.append(events)
                        index[key].append(lookup[fingerprint])
                    for limit in LIMITS:
                        group = {
                            k: metrics(events, limit)
                            for k, events in zip(cases, traces, strict=True)
                        }
                        totals = {
                            k: sum(v[k] for v in group.values())
                            for k in next(iter(group.values()))
                        }
                        rows.append(
                            {
                                "scenario": mode,
                                "cap": cap,
                                "deadline": limit,
                                "format": fmt,
                                "policy": policy,
                                "cases": len(cases),
                                **totals,
                                "allocations": len(cases) * len(valid),
                                "correct": totals["delivered"] * sum(valid),
                                "incorrect": totals["delivered"] * valid.count(False),
                                "verified": totals["confirmed"] * sum(valid),
                            }
                        )
                        if (mode, cap, limit) == PRIMARY:
                            pairs[f"{fmt}/{policy}"] = decisions(group, valid)
    anchor = pairs["tuple/single"]
    for row in rows:
        row["extra_turn_trials"] = None
        if (row["scenario"], row["cap"], row["deadline"]) == PRIMARY:
            group = pairs[row["format"] + "/" + row["policy"]]
            row["extra_turn_trials"] = sum(
                r["turns"] > anchor[k]["turns"]
                and (r["outcome"] == "pass" or anchor[k]["outcome"] == "wrong")
                for k, r in group.items()
            )
    with (folder / "summary.csv").open("w") as f:
        w = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    data = {
        "summary": rows,
        "index": index,
        "events": unique,
        "outcomes": outcomes,
        "expected": EXPECTED,
    }
    (folder / "traces.json").write_text(json.dumps(data, separators=(",", ":")) + "\n")
    if tool:
        report = {
            name: compare(anchor, group, tool)
            for name, group in pairs.items()
            if group is not anchor
        }
        (folder / "efficiency.json").write_text(json.dumps(report, indent=2) + "\n")
    return data


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--tool")
    build(BASE, parser.parse_args().tool)
