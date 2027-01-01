"""Fork/join simulation. Only the environment sees actual tool durations."""

import json
import random
from bisect import bisect_right
from itertools import accumulate
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / "docs/workflows"
SEEDS = list(range(3900, 3924))
PROFILES = ["wall", "smooth", "long", "effective", "instant"]
COSTS = [1, 0, 3]
POLICIES = ["fifo", "due", "fixed", "done", "live", "signal", "pin", "exact"]
PRIMARY = ["wall", 1, "live", "done"]
SLOTS = 5
IDS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def workload(seed, timings):
    rng = random.Random(seed)
    cdf = {k: list(accumulate(timings[k]["histogram"])) for k in ("wall", "effective")}
    jobs = []
    for lo, hi in [(1, 12), (21, 24), (41, 52)]:
        lengths = [3, 5, 7, 9] * 3
        windows = [18, 32] * 6
        rng.shuffle(lengths)
        rng.shuffle(windows)
        for work, window in zip(lengths, windows, strict=True):
            release = rng.randint(lo, hi)
            q = rng.random()
            wall, effective = [
                1 + bisect_right(bins, int(q * bins[-1])) for bins in cdf.values()
            ]
            jobs.append(
                {
                    "release": release,
                    "due": release + window - 1,
                    "work": work,
                    "wait": {
                        "wall": min(60, wall),
                        "long": min(300, wall),
                        "effective": min(60, effective),
                        "instant": 0,
                    },
                }
            )
    base, remainder = divmod(sum(j["wait"]["wall"] for j in jobs), len(jobs))
    high = set(rng.sample(range(len(jobs)), remainder))
    for i, j in enumerate(jobs):
        j["wait"]["smooth"] = base + int(i in high)
    return jobs


def protocol():
    timings = json.loads((BASE / "timings.json").read_text())
    return {
        "source": timings["sha256"],
        "seeds": SEEDS,
        "policies": POLICIES,
        "profiles": PROFILES,
        "costs": COSTS,
        "primary": PRIMARY,
        "slots": SLOTS,
        "ids": IDS,
        "assignments": [workload(seed, timings) for seed in SEEDS],
    }


def means(count, total, ages):
    # One four-round pseudo-observation. Both estimates round half up.
    base = total + 4
    n = count + 1
    completed = (2 * base + n) // (2 * n)
    m = n + len(ages)
    live = base + sum(max(completed, age + 1) for age in ages.values())
    return completed, (2 * live + m) // (2 * m)


def ranked_actions(state, tick, rule, cost, ages, returned, estimate, signals):
    forced = []
    ranked = []
    for i, s in state.items():
        release, due = s["release"], s["due"]
        left, prior = s["left"], s["last"]
        lock = s["lock"]
        keep = left and (lock or (rule == "pin" and prior == tick - 1 and prior > 0))
        if keep:
            forced.append((i, "H" if lock > 1 else "X"))
        resume = prior > 0 and prior < tick - 1
        analysis = left + (lock - 1 if lock else cost if resume and left else 0)
        if s["read"]:
            tool = 0
        elif i in returned:
            tool = 1
        elif i in ages:
            wait = max(1, estimate - ages[i])
            if rule == "signal":
                wait = min(2, wait) if signals[i] else max(3, wait)
            elif rule == "exact":
                wait = signals[i]
            tool = wait + 1
        else:
            tool = (signals[i] if rule == "exact" else estimate) + 2
        span = int(not s["plan"]) + max(analysis, tool) + 1
        slack = due - tick + 1 - span
        options = []
        if not s["plan"]:
            options.append(("P", span))
        elif left == 0 and s["read"]:
            options.append(("J", 1))
        else:
            if not s["launch"]:
                options.append(("L", tool))
            elif i in returned and not s["read"]:
                options.append(("R", tool))
            if left and not keep:
                options.append(("H" if resume and cost else "X", analysis))
        for stage, branch in options:
            if rule == "fifo":
                order = (release, i)
            elif rule == "due":
                order = (due, release, i)
            else:
                order = (
                    slack < 0,
                    slack if slack >= 0 else due,
                    due,
                    release,
                    i,
                    -branch,
                )
            ranked.append((order, "PLRXHJ".index(stage), i, stage))
    assert len(forced) <= SLOTS
    return sorted(forced), [(i, a) for _, _, i, a in sorted(ranked)]


def choose(state, tick, rule, cost, ages, returned, estimate, signals):
    forced, ranked = ranked_actions(
        state, tick, rule, cost, ages, returned, estimate, signals
    )
    return forced + ranked[: SLOTS - len(forced)]


def simulate(jobs, profile, cost, rule):
    arrivals = {}
    for i, j in enumerate(jobs):
        arrivals.setdefault(j["release"], []).append(i)
    active = {}
    pending = {}
    returned = set()
    n = total = tick = 0
    log = []
    while active or arrivals:
        tick += 1
        assert tick < 1000
        for i in arrivals.pop(tick, []):
            j = jobs[i]
            active[i] = {
                "release": tick,
                "due": j["due"],
                "left": j["work"],
                "plan": False,
                "launch": 0,
                "read": False,
                "lock": 0,
                "last": 0,
            }
        for i in list(pending):
            if pending[i] <= tick:
                n += 1
                total += tick - active[i]["launch"] - 1
                returned.add(i)
                del pending[i]
        ages = {i: tick - active[i]["launch"] - 1 for i in pending}
        completed, live = means(n, total, ages)
        estimate = 4 if rule == "fixed" else completed if rule == "done" else live
        signals = {}
        if rule == "exact":
            signals = {i: jobs[i]["wait"][profile] - ages.get(i, 0) for i in active}
        elif rule == "signal":
            signals = {i: d - tick <= 2 for i, d in pending.items()}
        choices = choose(active, tick, rule, cost, ages, returned, estimate, signals)
        log.append("".join(IDS[i] + stage for i, stage in choices))
        for i, stage in choices:
            s = active[i]
            if stage == "P":
                s["plan"] = True
            elif stage == "L":
                s["launch"] = tick
                pending[i] = tick + jobs[i]["wait"][profile] + 1
            elif stage == "R":
                s["read"] = True
                returned.remove(i)
            elif stage == "H":
                s["lock"] = s["lock"] - 1 if s["lock"] else cost
            elif stage == "X":
                s["last"] = tick
                s["left"] -= 1
                s["lock"] = 0
            else:
                del active[i]
    return log


if __name__ == "__main__":
    print(json.dumps(protocol(), separators=(",", ":")))
