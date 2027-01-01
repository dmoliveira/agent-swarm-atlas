"""Check published traces, write matched input pairs and rerun the host efficiency evaluator."""

import csv
import json
import math
import statistics
import subprocess
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

base = Path(__file__).resolve().parents[1] / "docs/runs"


def load(name):
    groups = defaultdict(dict)
    for row in map(json.loads, (base / (name + ".jsonl")).read_text().splitlines()):
        key = row["task"] + "-" + str(row["repeat"])
        arm = groups[row["arm"]]
        assert key not in arm and row["turns"] == len(row["trace"])
        assert row["tokens"] == sum(t["input"] + t["output"] for t in row["trace"])
        assert row["seconds"] >= 0 and row["outcome"] in [
            "pass",
            "wrong",
            "tokens",
            "timeout",
            "request",
        ]
        arm[key] = row
    assert len(groups) == (15 if name == "local" else 3)
    assert all(set(g) == set(groups["solo"]) and len(g) == 18 for g in groups.values())
    return groups


def hostrows(arm):
    return [
        {
            "task_id": k,
            "passed": r["outcome"] == "pass",
            "turns": r["turns"],
            "prompt_tokens": sum(t["input"] for t in r["trace"]),
            "completion_tokens": sum(t["output"] for t in r["trace"]),
            "cached_prompt_tokens": 0,
            **(
                {"elapsed_seconds": r["seconds"]}
                if r.get("seconds") is not None
                else {}
            ),
        }
        for k, r in sorted(arm.items())
    ]


def compare(a, b, tool):
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "pair.json"
        path.write_text(json.dumps({"baseline": hostrows(a), "candidate": hostrows(b)}))
        proc = subprocess.run(
            [sys.executable, tool, "--input", path, "--brief"],
            check=False,
            capture_output=True,
            text=True,
        )
        if proc.returncode not in (0, 1) or "turns" not in proc.stdout:
            raise RuntimeError(proc.stderr + proc.stdout)
        return proc.stdout.strip()


def summarize(name, arm, a, b):
    passed = lambda r: r["outcome"] == "pass"
    times = sorted(r["seconds"] * 1000 for r in b.values())
    return {
        "suite": name,
        "arm": arm,
        "runs": len(b),
        "passes": sum(map(passed, b.values())),
        "gained": sum(passed(b[k]) and not passed(a[k]) for k in a),
        "lost": sum(not passed(b[k]) and passed(a[k]) for k in a),
        "tokens": sum(r["tokens"] for r in b.values()),
        "turns": sum(r["turns"] for r in b.values()),
        "extra_turns_at_equal_or_better": sum(
            b[k]["turns"] > a[k]["turns"] and passed(b[k]) >= passed(a[k]) for k in a
        ),
        "p50_ms": round(statistics.median(times), 3),
        "p95_ms": round(times[math.ceil(0.95 * len(times)) - 1], 3),
    }


if __name__ == "__main__":
    suites = {n: load(n) for n in ["local", "coding", "neutral"]}
    stats = []
    reports = {}
    for name, groups in suites.items():
        for arm, b in sorted(groups.items()):
            a = groups["solo"]
            stats.append(summarize(name, arm, a, b))
            if len(sys.argv) > 1 and arm != "solo":
                reports[name + "/" + arm] = compare(a, b, sys.argv[1])
    for arm, b in sorted(suites["neutral"].items()):
        a = suites["coding"][arm]
        stats.append(summarize("prompt-change", arm, a, b))
        if len(sys.argv) > 1:
            reports["prompt/" + arm] = compare(a, b, sys.argv[1])
    if reports:
        (base / "efficiency.json").write_text(json.dumps(reports, indent=2) + "\n")
    with open(base / "summary.csv", "w") as f:
        writer = csv.DictWriter(f, fieldnames=list(stats[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(stats)
    print(
        "Validated",
        sum(x["runs"] for x in stats if x["suite"] != "prompt-change"),
        "runs",
    )
