"""Score settled effects and client receipts separately, offline."""

import argparse
import csv
import json
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from analyze import compare

BASE = Path(__file__).resolve().parents[2] / "docs/receipts"


def arm(records, policy):
    result = {}
    for r in records:
        if r["policy"] != policy:
            continue
        uid = r["id"]
        assert uid not in result
        receipt = r["reply"] == "ack " + uid
        writes = len(r["rows"])
        lookups = sum(x in ("hit", "miss") for x in r["events"])
        result[uid] = {
            "outcome": "pass"
            if receipt and r["rows"] == [[uid, "ack " + uid]]
            else "wrong",
            "receipt": receipt,
            "one": writes == 1,
            "duplicate": writes > 1,
            "absent": writes == 0,
            "false_success": receipt and writes != 1,
            "turns": len(r["sends"]) + lookups,
            "sends": len(r["sends"]),
            "lookups": lookups,
            "seconds": r["ms"] / 1000,
            "trace": [],
        }
    return result


def passed(r):
    return r["outcome"] == "pass"


def summarize(stage, k, rows, reference):
    assert rows.keys() == reference.keys()

    def count(field):
        return sum(r[field] for r in rows.values())

    return {
        "stage": stage,
        "policy": k,
        "tickets": len(rows),
        "confirmed_once": sum(map(passed, rows.values())),
        **{
            field: count(field)
            for field in (
                "receipt",
                "one",
                "duplicate",
                "absent",
                "false_success",
                "sends",
                "lookups",
                "turns",
            )
        },
        "gained": sum(passed(r) and not passed(reference[i]) for i, r in rows.items()),
        "lost": sum(not passed(r) and passed(reference[i]) for i, r in rows.items()),
        "extra_at_equal_or_better": sum(
            r["turns"] > reference[i]["turns"] and passed(r) >= passed(reference[i])
            for i, r in rows.items()
        ),
        "median_ms": round(
            statistics.median(r["seconds"] for r in rows.values()) * 1000, 3
        ),
    }


def score(source, dest, tool=None):
    results = []
    checks = {}
    for stage, ref in [("trials", "resend"), ("follow", "sqlite")]:
        records = json.loads((source / (stage + ".json")).read_text())["records"]
        arms = {p: arm(records, p) for p in dict.fromkeys(r["policy"] for r in records)}
        for k, rows in arms.items():
            results.append(summarize(stage, k, rows, arms[ref]))
            if tool and k != ref:
                checks[f"{stage} {k} vs {ref}"] = compare(arms[ref], rows, tool)
        if tool and stage == "follow":
            checks["follow first vs last"] = compare(arms["last"], arms["first"], tool)
    with (dest / "scores.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=results[0], lineterminator="\n")
        w.writeheader()
        w.writerows(results)
    if tool:
        (dest / "matched.json").write_text(json.dumps(checks, indent=2) + "\n")
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, default=BASE)
    parser.add_argument("--out", type=Path, default=BASE)
    parser.add_argument("--tool")
    args = parser.parse_args()
    score(args.source, args.out, args.tool)
