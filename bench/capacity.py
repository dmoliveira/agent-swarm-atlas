"""Bound in-flight tool calls while scheduling the two branches of each workflow."""

import json
import random
from itertools import pairwise

from sequence import BASE
from workflows import IDS, SLOTS, means, ranked_actions

PROFILES = ["ordered", "shuffled", "burst"]
LIMITS = [2, 1, 4, 36]
COSTS = [1, 0, 3]
RULES = ["due", "live", "slice", "pin", "open", "guard", "adaptive"]
PRIMARY = ["ordered", 2, 1, "adaptive", "pin"]


def protocol():
    # The same arrivals, deadlines and useful work as v3.9. Only tool waits vary.
    old = json.loads((BASE.parent / "workflows/protocol.json").read_text())
    waits = json.loads((BASE / "waits.json").read_text())
    groups = []
    for b, (jobs, durations) in enumerate(
        zip(old["assignments"], waits["sequences"], strict=True)
    ):
        ids = sorted(range(len(jobs)), key=lambda i: (jobs[i]["release"], i))
        values = durations.copy()
        random.Random(4100 + b).shuffle(values)
        center = sorted(ids, key=lambda i: abs(jobs[i]["release"] - 22))
        streams = {
            "ordered": dict(zip(ids, durations, strict=True)),
            "shuffled": dict(zip(ids, values, strict=True)),
            "burst": dict(zip(center, sorted(durations, reverse=True), strict=True)),
        }
        groups.append(
            [
                {**j, "wait": {k: v[i] for k, v in streams.items()}}
                for i, j in enumerate(jobs)
            ]
        )
    return {
        "assignments": groups,
        "seeds": old["seeds"],
        "profiles": PROFILES,
        "limits": LIMITS,
        "costs": COSTS,
        "policies": RULES,
        "primary": PRIMARY,
        "slots": SLOTS,
        "ids": IDS,
    }


def choose(state, t, rule, cost, ages, returned, estimate, free):
    force, options = ranked_actions(
        state, t, "due" if rule == "due" else "live", cost, ages, returned, estimate, {}
    )
    protect = rule in ("pin", "guard", "slice") or (rule == "adaptive" and cost > 0)
    keep = set()
    if protect:
        for i, j in state.items():
            if (
                j["last"]
                and j["last"] == t - 1
                and j["left"]
                and (rule != "slice" or j["streak"] % 3)
            ):
                keep.add(i)
    # Mandatory restoration always runs to its next useful turn.
    assert len(force) + len(keep) <= SLOTS
    promoted = None
    if free and rule in ("open", "guard", "adaptive"):
        queue = [
            (j["plan"], j["due"], i)
            for i, j in state.items()
            if j["plan"] and not j["launch"]
        ]
        if queue:
            plan, _, i = min(queue)
            if (
                len(force) + len(keep) == SLOTS
                and rule == "adaptive"
                and keep
                and t - plan - 1 >= cost
            ):
                victim = max(keep, key=lambda k: (state[k]["due"], state[k]["left"], k))
                keep.remove(victim)
            if len(force) + len(keep) < SLOTS:
                promoted = i
    chosen = force + [(k, "X") for k in sorted(keep)]
    if promoted is not None:
        chosen.append((promoted, "L"))
        free -= 1
    for i, act in options:
        if len(chosen) == SLOTS:
            break
        if act == "X" and i in keep:
            continue
        if act == "L":
            if not free or i == promoted:
                continue
            free -= 1
        chosen.append((i, act))
    return chosen


def simulate(jobs, profile, limit, cost, policy):
    active = {}
    pending = {}
    returned = set()
    arrivals = {}
    for i, j in enumerate(jobs):
        arrivals.setdefault(j["release"], []).append(i)
    n = total = 0
    log = []
    while active or arrivals:
        t = len(log) + 1
        assert t < 4000
        for i in arrivals.pop(t, []):
            j = jobs[i]
            active[i] = {
                "release": t,
                "due": j["due"],
                "left": j["work"],
                "plan": 0,
                "launch": 0,
                "read": False,
                "lock": 0,
                "last": 0,
                "streak": 0,
            }
        for i, at in list(pending.items()):
            if at == t:
                del pending[i]
                n += 1
                total += t - active[i]["launch"] - 1
                returned.add(i)
        ages = {i: t - active[i]["launch"] - 1 for i in pending}
        predicted = means(n, total, ages)[1]
        picks = choose(
            active, t, policy, cost, ages, returned, predicted, limit - len(pending)
        )
        log.append("".join(IDS[i] + act for i, act in picks))
        for i, act in picks:
            j = active[i]
            if act == "P":
                j["plan"] = t
            elif act == "L":
                j["launch"] = t
                pending[i] = t + jobs[i]["wait"][profile] + 1
            elif act == "R":
                j["read"] = True
                returned.remove(i)
            elif act == "X":
                j["streak"] = j["streak"] + 1 if j["last"] == t - 1 else 1
                j["left"] -= 1
                j["last"] = t
                j["lock"] = 0
            elif act == "H":
                j["lock"] = j["lock"] - 1 if j["lock"] else cost
            else:
                del active[i]
        assert len(pending) <= limit
    return log


def clustering(spec, profile):
    # Sum of within-sequence squared changes between neighboring waits.
    return sum(
        (x - y) ** 2
        for jobs in spec["assignments"]
        for x, y in pairwise(
            j["wait"][profile] for j in sorted(jobs, key=lambda j: j["release"])
        )
    )


if __name__ == "__main__":
    print(json.dumps(protocol(), separators=(",", ":")))
