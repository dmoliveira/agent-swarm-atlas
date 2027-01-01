"""Summarize transport separately from correctness after a cache write."""

import argparse
import csv
import json
from pathlib import Path

from analyze import compare
from topology import CASES, POLICIES, observe, protocol, retained, transmit

BASE = Path(__file__).resolve().parents[1] / "docs/topology"


def host(group):
    return {
        k: {
            "turns": r["turns"],
            "trace": [],
            "seconds": None,
            "outcome": "pass" if r["arrival"] else "wrong",
        }
        for k, r in group.items()
    }


def build(folder, tool=None):
    spec = protocol()
    assert json.loads((BASE / "protocol.json").read_text()) == spec
    traces = {
        p: {
            c: transmit(p, c)
            for mode, cases in CASES.items()
            if mode != "service" or p.startswith("board")
            for c in cases
        }
        for p in POLICIES
    }
    rows = []
    paired = {}
    for mode, cases in CASES.items():
        for limit in spec["deadlines"]:
            groups = {
                p: {k: observe(k, g[k], limit) for k in cases}
                for p, g in traces.items()
                if cases[0] in g
            }
            ref = next(iter(groups))
            baseline = groups[ref]
            for policy, g in groups.items():
                delivered = {k for k, v in g.items() if v["arrival"]}
                anchor = {k for k, v in baseline.items() if v["arrival"]}
                row = {
                    "scenario": mode,
                    "rounds": limit,
                    "policy": policy,
                    "cases": len(g),
                    "delivered": len(delivered),
                    "messages": sum(v["messages"] for v in g.values()),
                    "exposure": sum(v["exposure"] for v in g.values()),
                    "active_rounds": sum(v["turns"] for v in g.values()),
                    "baseline": ref,
                    "gains": len(delivered - anchor),
                    "losses": len(anchor - delivered),
                    "extra_round_trials": sum(
                        v["turns"] > baseline[k]["turns"]
                        and (k in delivered) >= (k in anchor)
                        for k, v in g.items()
                    ),
                }
                for stale in spec["stale"]:
                    for guard in [False, True]:
                        count = sum(
                            retained(v["arrival"], limit, stale, guard)
                            for v in g.values()
                        )
                        if guard:
                            assert count == len(delivered)
                        row[("guard_" if guard else "last_") + str(stale)] = count
                rows.append(row)
                if tool and limit == spec["primary"] and policy != ref:
                    paired[f"{mode}/{policy} vs {ref}"] = compare(
                        host(baseline), host(g), tool
                    )
    with (folder / "summary.csv").open("w") as f:
        out = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        out.writeheader()
        out.writerows(rows)
    (folder / "traces.json").write_text(
        json.dumps({"traces": traces, "summary": rows}, separators=(",", ":")) + "\n"
    )
    if tool:
        (folder / "efficiency.json").write_text(json.dumps(paired, indent=2) + "\n")
    return traces, rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--tool")
    build(BASE, parser.parse_args().tool)
