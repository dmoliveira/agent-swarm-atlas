"""Agent job scheduling with uncertain step counts. Only the simulator knows true work."""

import json
import random
from collections import defaultdict, deque
from statistics import mean

SEEDS = list(range(3800, 3820))
ESTIMATES = ["drift", "jitter", "blind", "exact"]
SLOTS = {"dip": [8, 2, 8], "flat": [6, 6, 6], "outage": [9, 0, 9]}
RULES = ["fifo", "due", "reachable", "short", "priority", "value", "correct", "reserve"]
PRIMARY = ["drift", "dip", "correct", "value"]
AGENTS = "ABCDEFG"


def generate(seed):
    rng = random.Random(seed)
    jobs = []
    for phase in range(3):
        routes = [a + b for a in AGENTS for b in AGENTS if a != b]
        lengths = [2, 3, 4, 5, 7, 11] * 7
        kinds = [
            (urg, high) for urg in [True, False] for high in [True, False, False]
        ] * 7
        rng.shuffle(routes)
        rng.shuffle(lengths)
        rng.shuffle(kinds)
        for route, work, (urgent, high) in zip(routes, lengths, kinds, strict=True):
            start = 40 * phase + rng.randint(1, 9 if phase == 1 else 30)
            jobs.append(
                {
                    "route": route,
                    "start": start,
                    "due": start + (11 if urgent else 25),
                    "high": high,
                    "work": work,
                    "noise": rng.randint(-2, 2),
                }
            )
    return jobs


def protocol():
    return {
        "seeds": SEEDS,
        "assignments": [generate(seed) for seed in SEEDS],
        "slots": SLOTS,
        "estimates": ESTIMATES,
        "rules": RULES,
        "primary": PRIMARY,
        "weight": 4,
        "grace": 12,
    }


def forecast(job, signal):
    if signal == "blind":
        return 5
    if signal == "exact":
        return job["work"]
    shift = 3 if signal == "drift" and job["start"] > 40 else 0
    return max(1, job["work"] + job["noise"] - shift)


def rank(rule, visible, tick, correction):
    # Each visible row holds only the original forecast and observed service.
    def key(row):
        i, start, due, high, guess, used = row
        left = max(1, guess + correction - used)
        late = max(0, tick + left - 1 - due)
        if rule == "fifo":
            return start, i
        if rule == "due":
            return due, start, i
        if rule == "reachable":
            return late > 0, due, start, i
        if rule == "short":
            return left, due, start, i
        if rule == "priority":
            return not high, due, start, i
        gain = (4 if high else 1) * max(0, 12 - late)
        return -gain / left, due, start, i

    order = sorted(visible, key=key)
    return [row[0] for row in order]


def simulate(jobs, guesses, slots, rule):
    pending = defaultdict(list)
    for i, job in enumerate(jobs):
        pending[job["start"]].append(i)
    live = {}
    used = [0] * len(jobs)
    errors = deque(maxlen=12)
    log = []
    while live or pending:
        tick = len(log) + 1
        assert tick < 500
        limit = slots[(tick - 1) // 40] if tick <= 120 else 6
        for i in pending.pop(tick, []):
            j = jobs[i]
            live[i] = (j["start"], j["due"], j["high"], guesses[i])
        correction = 0
        if rule in ("correct", "reserve") and errors:
            correction = min(3, max(-3, round(mean(errors))))
        order = rank(
            rule, [(i, *v, used[i]) for i, v in live.items()], tick, correction
        )
        if rule == "reserve" and tick > 80:
            old = [i for i in order if live[i][0] <= 80]
            take = set(old[: min(2, limit)])
            order = [i for i in order if i in take] + [
                i for i in order if i not in take
            ]
        chosen = order[:limit]
        for i in chosen:
            used[i] += 1
            if used[i] == jobs[i]["work"]:
                errors.append(used[i] - guesses[i])
                del live[i]
        log.append(chosen)
    return log


if __name__ == "__main__":
    print(json.dumps(protocol(), separators=(",", ":")))
