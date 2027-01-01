"""Regenerate the sweeps and independently audit actual tool and worker occupancy."""

import json
import sys
import tempfile
from itertools import pairwise
from pathlib import Path

sys.path.insert(0, str(Path("bench").resolve()))
from capacity import BASE, IDS, simulate
from capacity_report import build
from tool_times import SHA

old = BASE.parent / "workflows"
prior = json.loads((old / "protocol.json").read_text())
before = json.loads((old / "traces.json").read_text())
spec = json.loads((BASE / "protocol.json").read_text())
sample = json.loads((BASE / "waits.json").read_text())
assert sample["sha256"] == SHA and sample["eligible"] == 2666
assert len(sample["sequences"]) == len(spec["assignments"]) == 24
assert sum(map(sum, sample["sequences"])) == 7747
for b, jobs in enumerate(spec["assignments"]):
    block = sample["sequences"][b]
    assert len(jobs) == len(block) == 36 and 1 <= min(block) <= max(block) <= 60
    ordered = sorted(jobs, key=lambda j: j["release"])
    assert [j["wait"]["ordered"] for j in ordered] == block
    assert sorted(j["wait"]["shuffled"] for j in jobs) == sorted(block)
    assert [
        j["wait"]["burst"]
        for j in sorted(ordered, key=lambda j: abs(j["release"] - 22))
    ] == sorted(block, reverse=True)
    for cost in spec["costs"]:
        for rule in ("due", "live", "pin"):
            assert (
                simulate(prior["assignments"][b], "wall", 36, cost, rule)
                == before["logs"][f"wall/{cost}/{rule}"][b]
            )

with tempfile.TemporaryDirectory() as tmp:
    summary, logs = build(Path(tmp))
    for f in ("traces.json", "summary.csv", "summary.json"):
        assert (BASE / f).read_bytes() == (Path(tmp) / f).read_bytes(), f


def audit(jobs, run, profile, limit, cost, rule):
    work = [{a: [] for a in "PLRXHJ"} for j in jobs]
    busy = [0] * (len(run) + 1)
    queued = busy.copy()
    for t, s in enumerate(run, 1):
        assert len(s) <= 10
        for tag, k in zip(s[::2], s[1::2], strict=True):
            work[IDS.index(tag)][k].append(t)
    won = set()
    setup = []
    for i, (j, w) in enumerate(zip(jobs, work, strict=True)):
        (p,), (l,), (r,), (end,) = (w[k] for k in "PLRJ")
        ret = l + 1 + j["wait"][profile]
        assert j["release"] <= p < l < ret <= r < end
        assert p < w["X"][0] and w["X"][-1] < end
        assert len(w["X"]) == j["work"]
        expected = []
        streak = 1
        for a, b in pairwise(w["X"]):
            assert a < b
            if b > a + 1:
                assert b - a > cost + 1 and rule not in ("pin", "guard")
                if rule == "slice":
                    assert streak % 3 == 0
                expected.extend(range(b - cost, b))
                streak = 0
            streak += 1
        assert w["H"] == expected
        setup.append(len(expected))
        for t in range(l, ret):
            busy[t] += 1
        for t in range(p + 1, l):
            queued[t] += 1
        if end <= j["due"]:
            won.add(i)
    assert max(busy) <= limit
    full = sum(q > 0 and n == limit for q, n in zip(queued, busy, strict=True))
    return won, setup, full, sum(busy)


assert len(summary["rows"]) == len(logs) == 252
winner = {}
for row in summary["rows"]:
    profile, limit, cost, rule = (row[k] for k in ("profile", "limit", "cost", "rule"))
    head = f"{profile}/{limit}/{cost}/"
    key = head + rule
    if rule in ("pin", "guard"):
        assert logs[key] == logs[f"{profile}/{limit}/0/{rule}"]
    if rule == "adaptive" and cost == 0:
        assert logs[key] == logs[head + "open"]
    sets = set()
    extra = set()
    occupied = blocked = turns = 0
    for b, (jobs, run) in enumerate(zip(spec["assignments"], logs[key], strict=True)):
        won, setup, full, usage = audit(jobs, run, profile, limit, cost, rule)
        assert summary["details"][key][b] == [len(won), sum(setup), full, len(run)]
        sets.update((b, i) for i in won)
        extra.update((b, i) for i, c in enumerate(setup) if c)
        occupied += usage
        blocked += full
        turns += sum(setup)
    assert occupied == row["occupied"] == 8611 and blocked == row["full_rounds"]
    assert row["turns"] == 8640 + turns and row["setup"] == turns
    assert len(sets) == row["timely"]
    if rule == "adaptive":
        assert row["yielded"] * cost == turns
    winner[key] = (sets, extra)
for row in summary["rows"]:
    head = "/".join(str(row[k]) for k in ("profile", "limit", "cost")) + "/"
    base = winner[head + "pin"][0]
    wins, extra = winner[head + row["rule"]]
    assert row["gain_vs_pin"] == len(wins - base)
    assert row["loss_vs_pin"] == len(base - wins)
    assert row["extra_vs_pin"] == len(extra - (base - wins))
for control in ["pin", "guard"]:
    stats = summary["paired"]["adaptive vs " + control]
    a, b = [winner["ordered/2/1/" + rule][0] for rule in ("adaptive", control)]
    ds = [sum(j == i for j, k in a) - sum(j == i for j, k in b) for i in range(24)]
    assert (
        ds == stats["per_seed"] and [sum(ds) - v for v in ds] == stats["leave_one_out"]
    )
    print(
        "Adaptive vs",
        control,
        "gained",
        len(a - b),
        "lost",
        len(b - a),
        "extra",
        len(winner["ordered/2/1/adaptive"][1] - (b - a)),
    )
print("Verified 6,048 schedules, 217,728 workflows and 216 v3.9 controls.")

# Check the post-hoc worked example against both full event logs.
guarded, adaptive = (logs["ordered/2/1/" + k][12] for k in ("guard", "adaptive"))
assert guarded[:49] == adaptive[:49]


def rounds(run, job, action):
    return [
        t
        for t, line in enumerate(run, 1)
        if (IDS[job - 1], action) in zip(line[::2], line[1::2], strict=True)
    ]


assert rounds(guarded, 15, "L") == [53] and rounds(adaptive, 15, "L") == [50]
assert rounds(adaptive, 29, "H") == [57]
assert [rounds(s, 29, "L")[0] for s in [guarded, adaptive]] == [64, 61]
assert [rounds(s, 29, "X")[-1] for s in [guarded, adaptive]] == [55, 63]
html = (
    (BASE.parent / "capacity.html")
    .read_text()
    .split('id="recovered"')[1]
    .split("</table>")[0]
)
changed = 0
for i, job in enumerate(spec["assignments"][12], 1):
    a, b = [rounds(s, i, "J")[0] for s in [guarded, adaptive]]
    if b <= job["due"] < a:
        cells = "".join(f"<td>{x}</td>" for x in [i, job["due"], a, b, a - b])
        assert cells in html
        changed += 1
assert changed == html.count("<tr><td>") == 5
