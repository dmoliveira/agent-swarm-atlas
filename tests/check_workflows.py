"""Check each worker slot from the information available before that round."""

import json
import sys
import tempfile
from collections import Counter
from itertools import pairwise
from pathlib import Path

sys.path.insert(0, str(Path("bench").resolve()))
from tool_times import SHA
from workflow_report import build
from workflows import BASE, simulate

spec = json.loads((BASE / "protocol.json").read_text())
timings = json.loads((BASE / "timings.json").read_text())
assert SHA == spec["source"] == timings["sha256"]
for name in ["wall", "effective"]:
    d = timings[name]
    assert len(d["histogram"]) == 301 and sum(d["histogram"]) == d["positive"]
    assert d["excluded"] + d["positive"] == timings["tools"]
    assert d["over_60_seconds"] == sum(d["histogram"][60:])
    assert d["one_second_or_less"] == d["histogram"][0]
    assert d["over_300_seconds"] == d["histogram"][-1]
assert len(spec["assignments"]) == 24
for jobs in spec["assignments"]:
    assert sum(j["work"] for j in jobs) == 216
    assert sum(j["wait"]["smooth"] - j["wait"]["wall"] for j in jobs) == 0
    for j in jobs:
        assert min(60, j["wait"]["long"]) == j["wait"]["wall"]
    assert len(jobs) == 36 and Counter(j["due"] - j["release"] for j in jobs) == {
        17: 18,
        31: 18,
    }
with tempfile.TemporaryDirectory() as tmp:
    data = build(Path(tmp))
    for f in ("traces.json", "summary.csv"):
        assert (BASE / f).read_bytes() == (Path(tmp) / f).read_bytes(), f


def avg(values):
    return int(sum(values) / len(values) + 0.5)


def check(jobs, profile, cost, rule, run):
    ids = spec["ids"]
    work = [{k: [] for k in "PLRXHJ"} for _ in jobs]
    returns = {}
    forced = {}
    finished = []
    shadow = []
    for t, line in enumerate(run, 1):
        seen = [4] + [jobs[i]["wait"][profile] for i, r in returns.items() if r <= t]
        past = avg(seen)
        pending = {i: t - work[i]["L"][0] for i, r in returns.items() if r > t}
        estimate = avg(seen + [max(past, v) for v in pending.values()])
        if rule == "fixed":
            estimate = 4
        if rule == "done":
            estimate = past
        heap = []
        for i, j in enumerate(jobs):
            w = work[i]
            if w["J"] or j["release"] > t:
                continue
            left = j["work"] - len(w["X"])
            retry = bool(w["X"] and w["X"][-1] < t - 1 and left)
            analysis = left + (max(0, forced[i] - t) if i in forced else cost * retry)
            tool = 0
            if not w["L"]:
                tool = 2 + (j["wait"][profile] if rule == "exact" else estimate)
            elif not w["R"]:
                tool = 1
                if i in pending:
                    true = returns[i] - t
                    guess = max(1, estimate - pending[i] + 1)
                    if rule == "signal":
                        guess = sorted([1, guess, 2])[1] if true <= 2 else max(3, guess)
                    tool += true if rule == "exact" else guess
            slack = j["due"] - t - max(analysis, tool) - int(not w["P"])
            priority = (
                slack < 0,
                slack if slack >= 0 else j["due"],
                j["due"],
                j["release"],
                i,
            )
            if rule == "fifo":
                priority = (j["release"], i)
            if rule == "due":
                priority = (j["due"], j["release"], i)
            ready = []
            if not w["P"]:
                ready.append("P")
            elif not left and not tool:
                ready.append("J")
            else:
                if not w["L"]:
                    ready.append("L")
                if tool == 1:
                    ready.append("R")
                if left and i not in forced:
                    ready.append("H" if retry and cost else "X")
            for step in ready:
                length = analysis if step in "XH" else tool
                heap.append(
                    (
                        priority,
                        0 if rule in ("fifo", "due") else -length,
                        "PLRXHJ".index(step),
                        i,
                        step,
                    )
                )
        picks = [(i, "X" if due == t else "H") for i, due in sorted(forced.items())]
        picks.extend((i, step) for _, _, _, i, step in sorted(heap)[: 5 - len(picks)])
        assert len(picks) <= 5 and line == "".join(ids[i] + k for i, k in picks), (
            rule,
            profile,
            cost,
            t,
        )
        for i, k in picks:
            w = work[i]
            w[k].append(t)
            if k == "L":
                delay = jobs[i]["wait"][profile]
                returns[i] = t + delay + 1
                shadow.append(
                    (
                        past - delay,
                        avg(seen + [max(past, v) for v in pending.values()]) - delay,
                    )
                )
            if k == "H":
                forced.setdefault(i, t + cost)
            if k == "X":
                forced.pop(i, None)
                if rule == "pin" and len(w[k]) < jobs[i]["work"]:
                    forced[i] = t + 1
    assert not forced and run[-1]
    for j, w in zip(jobs, work, strict=True):
        assert all(len(w[k]) == 1 for k in "PLRJ")
        assert len(w["X"]) == j["work"]
        gap = sum(v - u > 1 for u, v in pairwise(w["X"]))
        assert len(w["H"]) == gap * cost
        end = w["J"][0]
        finished.append(
            (
                end <= j["due"],
                end - j["release"] + 1,
                abs(w["R"][0] - w["X"][-1]),
                gap,
                j["work"] + 4 + len(w["H"]),
            )
        )
    return finished, shadow


assert len(data["logs"]) == len(data["summary"]) == 120
pairs = {}
for row in data["summary"]:
    profile, cost, rule = [row[k] for k in ("profile", "cost", "policy")]
    logs = data["logs"][f"{profile}/{cost}/{rule}"]
    if rule == "pin":
        assert logs == data["logs"][f"{profile}/0/pin"]
    if profile == "instant" and rule == "live":
        assert logs == data["logs"][f"{profile}/{cost}/done"]
    results = []
    errors = []
    for jobs, run in zip(spec["assignments"], logs, strict=True):
        finished, shadow = check(jobs, profile, cost, rule, run)
        results.extend(finished)
        errors.extend(shadow)
    ok, flows, gaps, pauses, turns = zip(*results)
    pairs[profile, cost, rule] = ok, turns
    assert sum(ok) == row["timely"] and row["jobs"] == len(ok) == 864
    assert (
        sorted(flows)[820] == row["p95_flow"]
        and sorted(gaps)[820] == row["p95_branch_gap"]
    )
    assert (
        sum(pauses) == row["interruptions"]
        and sum(turns) == row["turns"] == 8640 + row["setup"]
    )
    if rule == "done":
        f = data["forecast"][f"{profile}/{cost}"]
        assert len(errors) == f["calls"] == 864
        for k, values in zip(("done", "live"), zip(*errors), strict=True):
            assert f[k + "_signed"] == sum(values)
            assert f[k + "_abs"] == sum(map(abs, values))

for row in data["summary"]:
    p, c, r = [row[k] for k in ("profile", "cost", "policy")]
    a, at = pairs[p, c, r]
    b, bt = pairs[p, c, "done"]
    assert sum(x and not y for x, y in zip(a, b, strict=True)) == row["gain_vs_done"]
    assert sum(y and not x for x, y in zip(a, b, strict=True)) == row["loss_vs_done"]
    assert (
        sum(u > v and x >= y for u, v, x, y in zip(at, bt, a, b, strict=True))
        == row["extra_at_equal_or_better"]
    )

# Delaying the first tool must not affect earlier decisions without an early signal.
for rule in ("fixed", "done", "live", "pin"):
    trace = data["logs"]["wall/1/" + rule][0]
    t, i = next(
        (t, spec["ids"].index(line[k - 1]))
        for t, line in enumerate(trace, 1)
        for k in range(1, len(line), 2)
        if line[k] == "L"
    )
    jobs = json.loads(json.dumps(spec["assignments"][0]))
    before = t + jobs[i]["wait"]["wall"]
    jobs[i]["wait"]["wall"] += 10
    assert simulate(jobs, "wall", 1, rule)[:before] == trace[:before]
print(
    "Verified 2,880 schedules, 103,680 workflow completions, paired forecasts, dependencies and restore costs"
)
