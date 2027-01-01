"""Dispatch eligible hops using only current capacity and visible work."""

import json
from collections import defaultdict

from queues import DATA, RECEIPT, tickets, workload

CAPS = {
    "dip": [60, 24, 60],
    "flat": [48, 48, 48],
    "rising": [24, 48, 72],
    "falling": [72, 48, 24],
    "pulse": [24, 72] * 12,
}
GAPS = {"burst": [5, 0, 5], "waves": [2, 2, 2]}
SEEDS = list(range(3700, 3736))
AGE = {"age6": 6, "age12": 12, "age24": 24}
POLICIES = [
    "deadline",
    "shortest",
    "slack",
    "safe_due",
    "safe_size",
    "auto",
    *AGE,
    "overdue",
]
PRIMARY = ["burst", "dip", "age12"]


def capacities(values):
    return [x for x in values for _ in range(96 // len(values))]


def protocol():
    return {
        "capacities": {k: capacities(v) for k, v in CAPS.items()},
        "gaps": GAPS,
        "drain": 48,
        "primary": PRIMARY,
        "seeds": SEEDS,
        "policies": POLICIES,
        "age": AGE,
        "data": DATA,
        "ack": RECEIPT,
        "batches": [workload(seed) for seed in SEEDS],
    }


def assignments(spec, arrival):
    groups = []
    for i in range(0, len(SEEDS), 3):
        jobs = []
        for block, gap in enumerate(spec["gaps"][arrival]):
            cohort = tickets(spec["batches"][i + block], gap)
            for j in cohort:
                j["release"] += block * 32
                j["deadline"] += block * 32
                jobs.append(j)
        groups.append(jobs)
    return groups


def pressure(eligible, due, left, tick, budget):
    work = 0
    for i in sorted(eligible, key=due.__getitem__):
        work += left[i]
        if work > budget * (due[i] - tick + 1):
            return True
    return False


def schedule(jobs, capacity, policy):
    due = [j["deadline"] for j in jobs]
    ready = [j["release"] for j in jobs]
    dist = [len(j["path"]) - 1 for j in jobs]
    hops = [d * 2 for d in dist]
    left = [d * (DATA + RECEIPT) for d in dist]
    releases = defaultdict(list)
    for i, tick in enumerate(ready):
        releases[tick].append(i)
    live = set()
    remaining = sum(hops)
    tick = 0
    sent = []
    modes = []
    assists = []
    while remaining:
        tick += 1
        assert tick < 600
        budget = capacity[tick - 1] if tick <= len(capacity) else 48
        live.update(releases.get(tick, ()))
        if not live:
            sent.append([])
            modes.append("-")
            continue
        pool = live
        late = set()
        slack = {i: due[i] - tick + 1 - hops[i] for i in live}
        if policy not in {"deadline", "shortest", "slack"}:
            late = {i for i in live if slack[i] < 0}
            pool = live - late
        if policy == "slack":
            mode, priority = "L", slack
        elif policy in {"shortest", "safe_size"}:
            mode, priority = "S", left
        elif policy in {"deadline", "safe_due"} or not pressure(
            pool, due, left, tick, budget
        ):
            mode, priority = "D", due
        else:
            mode, priority = "S", left
        modes.append(mode if pool else "R")
        order = [i for _, _, i in sorted((priority[i], ready[i], i) for i in pool)]
        order.extend(i for _, _, i in sorted((due[i], ready[i], i) for i in late))
        candidates = []
        if policy in AGE:
            candidates = [i for i in live if tick - ready[i] >= AGE[policy]]
        elif policy == "overdue" and tick % 4 == 0:
            candidates = [i for i in live if tick > due[i]]
        if candidates:
            _, chosen = min((ready[i], i) for i in candidates)
            order.remove(chosen)
            order.insert(0, chosen)
            assists.append(tick)
        service = []
        for i in order:
            cost = DATA if hops[i] > dist[i] else RECEIPT
            if cost > budget:
                break
            budget -= cost
            left[i] -= cost
            hops[i] -= 1
            ready[i] = tick + 1
            remaining -= 1
            service.append(i)
            if not hops[i]:
                live.remove(i)
        sent.append(service)
    return {"sent": sent, "modes": "".join(modes), "assists": assists}


if __name__ == "__main__":
    print(json.dumps(protocol(), indent=2))
