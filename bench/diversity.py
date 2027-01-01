"""Frozen v3.2 design. Only the worker prompt is sent to the local model."""

import argparse
import asyncio
import json
import random
import time
from pathlib import Path

from race import direct, request_sql
from repairs import CASES, STORES, TASKS, prompt, query, rows, vote

ROLES = ["database engineer", "reporting analyst", "quality engineer", "data auditor"]
METHODS = [
    "Rebuild the query directly from the issue. Ignore the broken query.",
    "Use named common table expressions to separate filtering from the final report.",
    "Before answering, check empty groups, duplicates, ties, and missing values silently.",
    "Use a subquery where helpful. Check that the final row order matches the issue.",
]
ARMS = ("plain", "roles", "methods", "both")
PROBES = [
    [(2, 15, "paid", 4), (1, 20, "void", 1), (2, 15, "paid", 1), (4, None, "paid", 5)],
    [
        (1, 7, "paid", 6),
        (1, 7, "paid", 6),
        (1, 2, "paid", 2),
        (3, -2, "paid", 1),
        (3, 23, "void", 4),
    ],
    [(2, 10, "void", 3), (4, 9, "void", 2)],
]


def held_out():
    cases = [
        [(1, 50, "void", 5), (2, 7, "void", 3), (3, 0, "void", 1)],
        [(4, None, "paid", 1), (4, None, "paid", 5), (2, None, "paid", 6)],
        [(3, 0, "paid", 8), (3, 0, "paid", 8), (1, -1, "paid", 8), (3, 0, "paid", 1)],
        [
            (2, -5, "paid", 5),
            (1, 5, "paid", 6),
            (2, 20, "paid", 1),
            (4, 20, "paid", 5),
            (1, 10, "paid", 1),
        ],
    ]
    rng = random.Random(32009)
    for size in range(5, 13):
        cases.append(
            [
                (
                    rng.randint(1, 4),
                    rng.choice([None, -8, 0, 3, 9, 9, 21]),
                    rng.choice(["paid", "paid", "void"]),
                    rng.randint(1, 9),
                )
                for _ in range(size)
            ]
        )
    return cases


HOLDOUT = held_out()


def expected(task, case):
    """Independent Python implementation for probe labels and reference cross-checks."""
    paid = [r for r in rows(case) if r[3] == "paid"]
    by = {s: [r for r in paid if r[1] == s] for s, _ in STORES}
    if task == "empty stores":
        return tuple((s, len(g)) for s, g in by.items())
    if task == "regional total":
        regions = dict(STORES)
        return tuple(
            (region, sum((r[2] or 0) for r in paid if regions[r[1]] == region))
            for region in sorted(set(regions.values()))
        )
    if task == "latest receipt":
        return tuple(
            (s, max(g, key=lambda r: (r[4], r[0]))[0]) for s, g in by.items() if g
        )
    if task == "joint winners":
        peak = max((r[2] for r in paid if r[2] is not None), default=None)
        return tuple((r[0],) for r in paid if peak is not None and r[2] == peak)
    if task == "inactive":
        return tuple((s,) for s, g in by.items() if not g)
    if task == "week boundary":
        week = [r for r in paid if "2026-01-01" <= r[4] <= "2026-01-05"]
        return ((len(week), sum(r[2] or 0 for r in week)),)
    if task == "repeat sales":
        days = {s: len({r[4] for r in g}) for s, g in by.items()}
        return tuple((s, count) for s, count in days.items() if count >= 2)
    if task == "running balance":
        totals = []
        for g in by.values():
            running = 0
            for r in sorted(g, key=lambda r: (r[4], r[0])):
                running += r[2] or 0
                totals.append((r[0], running))
        return tuple(sorted(totals))
    raise ValueError(task)


def message(task, arm, index):
    role = f"You are a {ROLES[index]}.\n" if arm in ("roles", "both") else ""
    method = METHODS[index] + "\n" if arm in ("methods", "both") else ""
    return role + method + prompt(task)


def decisions(task, trace):
    """Choose before scoring, with no held-out data available to the selector."""
    scores = [
        sum(query(t["sql"], case) == expected(task, case) for case in PROBES)
        for t in trace
    ]
    leaders = [i for i, s in enumerate(scores) if s == max(scores)]
    return vote(trace), leaders[vote([trace[i] for i in leaders])], scores


def plan():
    schedule = [(arm, task, i) for arm in ARMS for task in TASKS for i in range(3)]
    random.Random(320).shuffle(schedule)
    return schedule


def manifest():
    assert len({tuple(c) for c in [*CASES, *PROBES, *HOLDOUT]}) == len(CASES) + 15
    for task, (_, bad, reference) in TASKS.items():
        for case in [*CASES, *PROBES, *HOLDOUT]:
            assert expected(task, case) == query(reference, case), task
        assert any(query(bad, c) != expected(task, c) for c in HOLDOUT), task
    return {
        "roles": ROLES,
        "methods": METHODS,
        "probes": PROBES,
        "holdout": HOLDOUT,
        "schedule": plan(),
        "seed": "1000 + 10 × repeat + worker, zero based",
        "model": "Qwen2.5 Coder 1.5B Instruct Q4_K_M",
        "temperature": 0.4,
        "max_tokens": 170,
    }


def worker(job):
    arm, task, i, j = job
    return request_sql("1.5B", message(task, arm, j), 1000 + 10 * i + j)


async def collect(path):
    await asyncio.to_thread(request_sql, "1.5B", prompt("empty stores"), 700)
    with path.open("x") as f:
        for k, (arm, task, i) in enumerate(plan(), 1):
            start = time.perf_counter()
            trace = await direct([(arm, task, i, j) for j in range(4)], worker)
            seconds = round(time.perf_counter() - start, 6)
            print(
                json.dumps(
                    {
                        "arm": arm,
                        "task": task,
                        "repeat": i,
                        "seconds": seconds,
                        "trace": trace,
                    }
                ),
                file=f,
                flush=True,
            )
            print(k, arm, task, i, seconds, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    frozen = Path("docs/diversity/protocol.json")
    spec = json.dumps(manifest(), indent=2, ensure_ascii=False) + "\n"
    if args.out:
        assert frozen.read_text() == spec
        asyncio.run(collect(args.out))
    else:
        print(spec, end="")
