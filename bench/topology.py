"""One fact, seven workers. The topology clock counts synchronous link batches."""

import json
from collections import deque
from itertools import combinations, pairwise, permutations

WORKERS = "ABCDEFG"
GRAPHS = {
    "star": ["A" + w for w in WORKERS[1:]],
    "tree": ["AB", "AC", "BD", "BE", "CF", "CG"],
    "ring": ["AB", "BC", "CD", "DE", "EF", "FG", "GA"],
    "mesh": ["".join(pair) for pair in combinations(WORKERS, 2)],
    "board": [w + "S" for w in WORKERS],
}
POLICIES = [
    g + "-" + mode for mode in ("flood", "direct") for g in GRAPHS if g != "board"
] + ["board-open", "board-scoped"]
CASES = {
    mode: [
        a + b + x
        for a, b in permutations(WORKERS, 2)
        for x in choices
        if x not in (a, b)
    ]
    for mode, choices in [("healthy", "-"), ("offline", WORKERS), ("service", "S")]
}


def protocol():
    return {
        "workers": WORKERS,
        "graphs": GRAPHS,
        "policies": POLICIES,
        "cases": CASES,
        "deadlines": list(range(1, 7)),
        "stale": [1, 2, 3],
        "primary": 3,
        "cache": 2,
    }


def adjacent(graph, w):
    return sorted(edge.replace(w, "") for edge in GRAPHS[graph] if w in edge)


def route(graph, src, dst):
    queue = deque([src])
    known = {src}
    while queue:
        path = queue.popleft()
        if path[-1] == dst:
            return path
        for w in adjacent(graph, path[-1]):
            if w not in known:
                known.add(w)
                queue.append(path + w)
    raise ValueError(graph)


def transmit(policy, case):
    graph, mode = policy.split("-")
    src, dst, down = case
    assert down != "S" or graph == "board"
    if graph == "board":
        receivers = WORKERS.replace(src, "") if mode == "open" else dst
        return [[src + "S"]] + ([["S" + w for w in receivers]] if down != "S" else [])
    if mode == "direct":
        path = route(graph, src, dst)
        result = []
        for a, b in pairwise(path):
            result.append([a + b])
            if b == down:
                break
        return result
    seen = {src}
    senders = {src: ""}
    result = []
    while senders and dst not in seen:
        batch = [
            a + b
            for a in sorted(senders)
            for b in adjacent(graph, a)
            if b != senders[a]
        ]
        if not batch:
            break
        result.append(batch)
        senders = {}
        for a, b in batch:
            if b != down and b not in seen:
                seen.add(b)
                senders[b] = a
    return result


def observe(case, trace, deadline):
    src, dst, down = case
    batches = trace[:deadline]
    received = {b for batch in batches for _, b in batch if b != down}
    return {
        "arrival": len(batches) if dst in received else 0,
        "turns": len(batches),
        "messages": sum(map(len, batches)),
        "exposure": len(received - {src, dst, "S"}),
    }


def retained(arrival, deadline, stale, guard):
    value = 0
    for tick in range(1, deadline + 1):
        if tick == arrival:
            value = 2
        if tick == stale:
            value = max(value, 1) if guard else 1
    return value == 2


if __name__ == "__main__":
    print(json.dumps(protocol(), indent=2))
