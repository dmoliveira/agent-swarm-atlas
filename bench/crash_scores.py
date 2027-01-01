"""Rebuild the crash tables from the saved observations, without launching workers."""

import argparse
import csv
import json
from pathlib import Path

from analyze import compare
from crash import CUTS, RULES, WIDTHS

BASE = Path(__file__).resolve().parents[1] / "docs/crash"


def arm(records, rule):
    result = {}
    for r in records:
        if r["rule"] != rule:
            continue
        key = r["id"]
        rows = r["final"]["rows"]
        done = r["final"]["local"] == "done"
        ok = (
            done and len(rows) == 1 and rows[0][0] == key and rows[0][2] == "ack " + key
        )
        sends = sum("send" in t for t in r["workers"]) + int(
            r["recovery"] in ("commit", "reuse")
        )
        assert key not in result
        result[key] = {
            "outcome": "pass" if ok else "wrong",
            "turns": 1 + sends,
            "trace": [],
            "seconds": r["ms"] / 1000,
            "confirmed_once": int(ok),
            "missing": int(not rows),
            "duplicates": int(len(rows) > 1),
            "excess": max(0, len(rows) - 1),
            "unconfirmed": int(not done),
            "sends": sends,
            "writes": len(rows),
        }
    return result


def score(source, out, tool=None):
    records = json.loads(source.read_text())["records"]
    scores = []
    for width in [0, *WIDTHS]:
        for cut in ["all", *CUTS]:
            selected = [
                r
                for r in records
                if (not width or r["width"] == width)
                and (cut == "all" or r["cut"] == cut)
            ]
            arms = {k: arm(selected, k) for k in RULES}
            base = arms["check"]
            for rule, items in arms.items():
                assert items.keys() == base.keys()
                scores.append(
                    {
                        "workers": width or "all",
                        "exit_point": cut,
                        "rule": rule,
                        "tickets": len(items),
                        **{
                            k: sum(r[k] for r in items.values())
                            for k in [
                                "confirmed_once",
                                "missing",
                                "duplicates",
                                "excess",
                                "unconfirmed",
                                "sends",
                                "writes",
                            ]
                        },
                        "extra_at_equal_or_better": sum(
                            r["turns"] > base[i]["turns"]
                            and r["confirmed_once"] >= base[i]["confirmed_once"]
                            for i, r in items.items()
                        ),
                    }
                )
            if tool and not width and cut == "all":
                checks = {
                    k + " vs check": compare(base, v, tool)
                    for k, v in arms.items()
                    if k != "check"
                }
                checks["both vs key"] = compare(arms["key"], arms["both"], tool)
                checks["key vs both"] = compare(arms["both"], arms["key"], tool)
                (out / "matched.json").write_text(json.dumps(checks, indent=2) + "\n")
    with (out / "scores.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=scores[0], lineterminator="\n")
        w.writeheader()
        w.writerows(scores)
    return scores


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, default=BASE / "trials.json")
    parser.add_argument("--out", type=Path, default=BASE)
    parser.add_argument("--tool")
    args = parser.parse_args()
    score(args.source, args.out, args.tool)
