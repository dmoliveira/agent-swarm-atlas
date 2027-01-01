"""Deterministic ring transport and stock allocation with fixed message encodings."""

import json

from topology import CASES, WORKERS, route

SCENARIOS = {k: CASES[k] for k in ("offline", "healthy")}
SCENARIOS["lost"] = CASES["healthy"]
POLICIES = ["single", "parallel", "hedge", "timeout"]
FORMATS = ["record", "tuple", "lossy"]
CAPS = [64, 128, 256, 512, 1024]
LIMITS = [6, 10, 14]
RESERVES = [0, 2, 4]
PRIMARY = ("offline", 128, 10)


def encode(value):
    return json.dumps(value, separators=(",", ":"))


ACK = encode([42, 2])


def payload(fmt, held):
    fields = {
        "ticket": 42,
        "revision": 2,
        "available": 8,
        "reserved": held,
        "requested": 6,
    }
    if fmt == "lossy":
        del fields["reserved"]
    return encode(fields if fmt == "record" else list(fields.values()))


def allocate(wire):
    data = json.loads(wire)
    if isinstance(data, dict):
        stock, held, asked = data["available"], data["reserved"], data["requested"]
    elif len(data) == 5:
        _, _, stock, held, asked = data
    else:
        _, _, stock, asked = data
        held = 0
    return min(asked, stock - held)


def length(wire):
    return len(wire.encode("utf-8"))


def protocol():
    return {
        "scenarios": SCENARIOS,
        "policies": POLICIES,
        "formats": FORMATS,
        "budgets": CAPS,
        "deadlines": LIMITS,
        "primary": list(PRIMARY),
        "reserved": RESERVES,
        "ack": ACK,
        "payloads": {f: [payload(f, h) for h in RESERVES] for f in FORMATS},
    }


def arcs(src, dst):
    short = route("ring", src, dst)
    i = WORKERS.index(src)
    sign = -1 if WORKERS[(i + 1) % 7] == short[1] else 1
    other = "".join(WORKERS[(i + j * sign) % 7] for j in range(9 - len(short)))
    assert other[-1] == dst
    return short, other


def simulate(case, policy, fmt, cap, lose_ack=False):
    """Log one unconstrained-in-time run. Every deadline is a prefix."""
    src, dst, down = case
    short, long = arcs(src, dst)
    wait = {"single": None, "parallel": 0, "hedge": 2, "timeout": 2 * (len(short) - 1)}[
        policy
    ]
    active = [("data", "primary", short)]
    confirmed = False
    events = []
    budget = cap
    size = length(payload(fmt, 0))
    for tick in range(1, max(LIMITS) + 1):
        if wait == tick - 1 and not confirmed:
            active.append(("data", "backup", long))
        following = []
        for kind, lane, path in sorted(
            active, key=lambda p: (p[0] != "ack", p[1] != "primary")
        ):
            a, b = path[:2]
            cost = size if kind == "data" else length(ACK)
            if cost > budget:
                status = "blocked"
                cost = 0
            else:
                budget -= cost
                if b == down:
                    status = "offline"
                elif kind == "ack" and lose_ack:
                    status = "lost"
                    lose_ack = False
                elif len(path) > 2:
                    status = "relay"
                    following.append((kind, lane, path[1:]))
                elif kind == "data":
                    status = "delivered"
                    following.append(
                        ("ack", lane, (short if lane == "primary" else long)[::-1])
                    )
                else:
                    status = "confirmed"
                    confirmed = True
            events.append([tick, lane, kind, a + b, status, cost])
        active = following
    assert not active
    return events


if __name__ == "__main__":
    print(json.dumps(protocol(), indent=2))
