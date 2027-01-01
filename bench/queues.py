"""Ordered downstream service under a shared byte cap. Rounds start at one."""

import json
import random
from string import ascii_letters

from recovery import ACK, WORKERS, arcs, length, payload

DATA = length(payload("tuple", 4))
RECEIPT = length(ACK)
SEEDS = list(range(3600, 3612))
GAPS = [0, 2, 8]
BUDGETS = [24, 48, 96]
WINDOWS = [0, 2, 1]
TARGETS = {"ack25": 25, "ack50": 50, "ack100": 100}
POLICIES = ["fifo", "urgent", "deadline", "shortest", "rotate", *TARGETS]
PRIMARY = [2, 48]
SYMBOLS = ascii_letters[:42]


def workload(seed):
    rng = random.Random(seed)
    jobs = []
    for i, src in enumerate(WORKERS):
        group = []
        for distance in range(1, 4):
            direction = rng.choice([-1, 1])
            for sign in (direction, -direction):
                dest = WORKERS[(i + distance * sign) % len(WORKERS)]
                path = arcs(src, dest)[0]
                group.append({"path": path, "urgent": sign == direction})
        rng.shuffle(group)
        for wave, job in enumerate(group):
            jobs.append({**job, "wave": wave})
    rng.shuffle(jobs)
    return jobs


def tickets(jobs, gap):
    return [
        dict(
            job,
            release=1 + gap * job["wave"],
            deadline=gap * job["wave"]
            + 2 * (len(job["path"]) - 1)
            + (5 if job["urgent"] else 22),
        )
        for job in jobs
    ]


def protocol():
    return {
        "seeds": SEEDS,
        "gaps": GAPS,
        "budgets": BUDGETS,
        "windows": WINDOWS,
        "policies": POLICIES,
        "primary": PRIMARY,
        "data": DATA,
        "receipt": RECEIPT,
        "symbols": SYMBOLS,
        "workloads": [workload(seed) for seed in SEEDS],
    }


def schedule(jobs, budget, policy, window):
    n = len(jobs)
    ready = [job["release"] for job in jobs]
    dist = [len(job["path"]) - 1 for job in jobs]
    author = [WORKERS.index(job["path"][0]) for job in jobs]
    steps = [0] * n
    queue = []
    cursor = 0
    tick = 0
    remaining = sum(2 * d for d in dist)
    trace = []

    def size(i):
        return DATA if steps[i] < dist[i] else RECEIPT

    def rank(i):
        if policy == "urgent":
            return not jobs[i]["urgent"]
        if policy == "fifo":
            return 0
        if policy == "rotate":
            return (author[i] - cursor) % len(WORKERS)
        if policy == "shortest":
            return (
                max(0, dist[i] - steps[i]) * DATA
                + min(dist[i], 2 * dist[i] - steps[i]) * RECEIPT
            )
        return jobs[i]["deadline"]

    def order(i):
        return (rank(i), ready[i], i)

    while remaining:
        tick += 1
        assert tick < 500
        available = [
            i
            for i in range(n)
            if ready[i] <= tick and steps[i] < 2 * dist[i] and i not in queue
        ]
        queued = sum(map(size, queue))
        ack = sum(RECEIPT for i in queue if size(i) == RECEIPT)
        admitted = []
        while available:
            choices = available
            if ack * 100 < TARGETS.get(policy, 0) * budget:
                choices = [i for i in available if size(i) == RECEIPT] or available
            i = min(choices, key=order)
            if window and queued + size(i) > window * budget:
                break
            queue.append(i)
            admitted.append(SYMBOLS[i])
            available.remove(i)
            queued += size(i)
            if size(i) == RECEIPT:
                ack += RECEIPT
            cursor = (author[i] + 1) % len(WORKERS)
        sent = []
        capacity = budget
        while queue and size(queue[0]) <= capacity:
            i = queue.pop(0)
            capacity -= size(i)
            steps[i] += 1
            remaining -= 1
            ready[i] = tick + 1
            sent.append(SYMBOLS[i])
        trace.append(("".join(admitted), "".join(sent)))
    return trace


if __name__ == "__main__":
    print(json.dumps(protocol(), indent=2))
