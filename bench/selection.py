"""Replay saved candidates with one post-hoc regression input. No inference."""

import json
from collections import Counter
from pathlib import Path

from repairs import CASES, TASKS, grade, query, rows, vote

# Store 1's first two paid orders tie for latest. Its largest paid ID is older.
LATE = [
    (1, 12, "paid", 8),
    (1, 11, "paid", 8),
    (1, 19, "paid", 2),
    (2, 23, "paid", 4),
    (1, 40, "void", 9),
    (2, 23, "paid", 4),
]


def extra(task, sql):
    expected = query(TASKS[task][2], LATE)
    assert expected is not None
    return query(sql, LATE) == expected


def inspect_trial(r):
    trace = r["trace"]
    selected = vote(trace)
    assert r["selected"] == selected
    answers = [query(t["sql"], CASES[0]) for t in trace]
    valid = Counter(v for v in answers if v is not None)
    groups = list(valid)
    checks = [[*grade(r["task"], t["sql"]), extra(r["task"], t["sql"])] for t in trace]
    assert checks[selected][:-1] == r["checks"]
    return {
        "task": r["task"],
        "repeat": r["repeat"],
        "width": r["width"],
        "arm": r["arm"],
        "model": r["model"],
        "groups": [groups.index(v) + 1 if v is not None else 0 for v in answers],
        "checks": checks,
        "selected": selected,
        "tied": bool(valid) and list(valid.values()).count(max(valid.values())) > 1,
    }


def export(folder):
    data = {
        "case": rows(LATE),
        "expected": {task: query(ref, LATE) for task, (_, _, ref) in TASKS.items()},
    }
    for name in ("model15", "model3", "race"):
        data[name] = [
            inspect_trial(json.loads(line))
            for line in (folder / f"{name}.jsonl").read_text().splitlines()
        ]
    (folder / "selection.json").write_text(
        json.dumps(data, separators=(",", ":")) + "\n"
    )
    return data


if __name__ == "__main__":
    from report import report

    base = Path("docs/experiments")
    export(base)
    for suite, files in [
        ("models", ["model15.jsonl", "model3.jsonl"]),
        ("race", ["race.jsonl"]),
    ]:
        report(base, suite + "-audit", files, extended=True)
