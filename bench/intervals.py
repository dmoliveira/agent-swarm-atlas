"""Descriptive paired intervals over tasks, not independent model calls."""

import json
from collections import defaultdict
from itertools import product

from analyze import base, load


def bounds(a, b):
    d = defaultdict(list)
    for key, x in a.items():
        d[x["task"]].append((b[key]["outcome"] == "pass") - (x["outcome"] == "pass"))
    values = [sum(v) / len(v) for v in d.values()]
    n = len(values)
    scores = sorted(sum(row) * 100 / n for row in product(values, repeat=n))
    return [round(scores[int(p * (len(scores) - 1))], 2) for p in [0.025, 0.975]]


if __name__ == "__main__":
    runs = {n: load(n) for n in ["local", "coding", "neutral"]}
    ci = {
        suite: {arm: bounds(g["solo"], a) for arm, a in g.items()}
        for suite, g in runs.items()
    }
    ci["prompt"] = {k: bounds(runs["coding"][k], a) for k, a in runs["neutral"].items()}
    (base / "intervals.json").write_text(json.dumps(ci, indent=2) + "\n")
