"""Policy definitions for the adaptive replay. The selector receives no final labels."""

import json
import random
from collections import Counter

from diversity import HOLDOUT, PROBES, expected
from repairs import CASES, TASKS, query

DUPLICATE = [
    (2, 6, "paid", 2),
    (2, 3, "paid", 2),
    (3, 13, "void", 1),
    (1, 10, "paid", 3),
    (1, 11, "paid", 1),
]
GATES = {"loose": (3, 2), "strict": (3, 3), "plus": (4, 4)}
PLAIN = ["p0", "p1", "p2", "p3"]
METHODS = ["m0", "m1", "m2", "m3"]
POLICIES = {
    "small": ["p0"],
    "large": ["big"],
    "vote": PLAIN,
    "locked": PLAIN,
    "retry": PLAIN,
    "escalate": ["p0", "big"],
    "recruit": ["p0", *METHODS],
    "hybrid": ["p0", *METHODS, "big"],
    "full": ["p0", *METHODS, "big"],
}


def fixtures():
    rng = random.Random(33001)
    cases = []
    for i in range(24):
        rows = [
            (
                rng.randint(1, 4),
                rng.choice([None, -11, 0, 2, 8, 8, 19]),
                rng.choice(["paid", "paid", "void"]),
                rng.randint(1, 10),
            )
            for _ in range(3 + i % 13)
        ]
        if i % 4 == 0:
            rows = [r for r in rows if r[0] != 4] + [
                (4, 17, "paid", 7),
                (4, 13, "paid", 7),
            ]
        if i % 4 == 1:
            rows = [r for r in rows if r[0] != 2] + [
                (2, 8, "paid", 9),
                (2, 9, "paid", 2),
            ]
        if i % 4 == 2:
            rows = [(s, None, "paid", d) for s, _, _, d in rows]
        cases.append(rows)
    return cases


def protocol():
    cases = fixtures()
    existing = [*CASES, *PROBES, DUPLICATE, *HOLDOUT]
    assert len({tuple(c) for c in cases + existing}) == len(cases + existing)
    for task, (_, broken, good) in TASKS.items():
        for case in [*cases, *PROBES, DUPLICATE]:
            assert expected(task, case) == query(good, case)
        assert any(expected(task, c) != query(broken, c) for c in cases)
    return {
        "policies": POLICIES,
        "gates": GATES,
        "probes": [*PROBES, DUPLICATE],
        "test": cases,
    }


def decide(policy, gate, fetch, rotation=0):
    order = POLICIES[policy]
    if rotation:
        shift = {k: METHODS[(i + rotation) % 4] for i, k in enumerate(METHODS)}
        order = [shift.get(k, k) for k in order]
    seen = []
    if policy in ("small", "large"):
        return order, order[0], "solo"
    if policy in ("vote", "locked"):
        votes = Counter()
        first = {}
        for name in order:
            seen.append(name)
            signature = fetch(name)["sample"]
            if signature is not None:
                votes[signature] += 1
                first.setdefault(signature, name)
            if policy == "locked" and votes and len(seen) < len(order):
                lead = votes.most_common(2)
                runner = lead[1][1] if len(lead) == 2 else 0
                if lead[0][1] > runner + len(order) - len(seen):
                    return seen, first[lead[0][0]], "locked"
        return seen, first[votes.most_common(1)[0][0]] if votes else seen[0], "vote"
    n, cutoff = GATES[gate]
    best = -1
    for name in order:
        seen.append(name)
        hits = sum(fetch(name)["probes"][:n])
        if hits > best:
            best = hits
            winner = name
        if policy != "full" and hits >= cutoff:
            return seen, name, "accepted"
    return seen, winner, "full" if policy == "full" else "fallback"


if __name__ == "__main__":
    print(json.dumps(protocol(), indent=2))
