"""Retain original scores and record the square-expression correction without new inference."""

import json
from pathlib import Path

from coding import check, tasks

root = Path(__file__).resolve().parents[1] / "docs/runs"
for name in ["coding", "neutral"]:
    path = root / (name + ".jsonl")
    rows = list(map(json.loads, path.read_text().splitlines()))
    for row in rows:
        _, *parts = next(x for x in tasks if x[0] == row["task"])
        replies = [x["reply"] for x in row["trace"]]
        if row["arm"] == "solo":
            replies = (replies[0].split(";") + [""])[:2]
        passed = sum(check(s, p[1]) for s, p in zip(replies, parts))
        if passed != row["passed_functions"]:
            assert "x**2" in replies and row["outcome"] == "wrong"
            row.update(
                initial_outcome=row["outcome"],
                initial_passed_functions=row["passed_functions"],
                outcome="pass" if passed == 2 else "wrong",
                passed_functions=passed,
            )
            print(row["task"], row["arm"], row["repeat"], row["outcome"])
    path.write_text("".join(json.dumps(row) + "\n" for row in rows))
