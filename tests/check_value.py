"""Rebuild schedules, then check actions from visible state and reprice completed jobs."""

import json
import sys
import tempfile
from collections import Counter
from fractions import Fraction
from itertools import pairwise
from pathlib import Path
from statistics import median

sys.path.insert(0, str(Path("bench").resolve()))
from value import forecast, simulate
from value_report import BASE, build

spec = json.loads((BASE / "protocol.json").read_text())
with tempfile.TemporaryDirectory() as temp:
    folder = Path(temp)
    data = build(folder)
    for filename in ("summary.csv", "traces.json"):
        assert (BASE / filename).read_bytes() == (folder / filename).read_bytes()

jobs_list = spec["assignments"]
assert len(jobs_list) == 20 and min(spec["seeds"]) > max(
    json.loads((BASE.parent / "dispatch/protocol.json").read_text())["seeds"]
)
for jobs in jobs_list:
    for start in (0, 42, 84):
        batch = jobs[start : start + 42]
        assert len({j["route"] for j in batch}) == 42
        assert Counter(j["work"] for j in batch) == dict.fromkeys(
            [2, 3, 4, 5, 7, 11], 7
        )
        assert Counter((j["due"] - j["start"], j["high"]) for j in batch) == {
            (11, True): 7,
            (25, True): 7,
            (11, False): 14,
            (25, False): 14,
        }


def audit(jobs, signal, caps, rule, log):
    predictions = []
    for j in jobs:
        error = j["noise"] - 3 * (signal == "drift" and j["start"] >= 41)
        predictions.append(
            {"exact": j["work"], "blind": 5}.get(signal, max(1, j["work"] + error))
        )
    turns = [[] for j in jobs]
    feedback = []
    for tick, picks in enumerate(log, 1):
        limit = caps[(tick - 1) // 40] if tick <= 120 else 6
        sample = feedback[-12:]
        fix = 0
        if rule in ("correct", "reserve") and sample:
            fix = max(-3, min(3, round(Fraction(sum(sample), len(sample)))))
        pool = []
        for i, j in enumerate(jobs):
            if j["start"] > tick or len(turns[i]) >= j["work"]:
                continue
            remaining = max(1, predictions[i] - len(turns[i]) + fix)
            slack = j["due"] - tick - remaining + 1
            if rule == "fifo":
                key = (j["start"], i)
            else:
                if rule == "due":
                    rank = 0
                elif rule == "reachable":
                    rank = int(slack < 0)
                elif rule == "priority":
                    rank = int(not j["high"])
                elif rule == "short":
                    rank = remaining
                else:
                    scale = 4 if j["high"] else 1
                    # Common denominator for every possible remaining length (1–16).
                    rank = -scale * max(0, min(12, 12 + slack)) * (720720 // remaining)
                key = rank, j["due"], j["start"], i
            pool.append(key)
        order = [k[-1] for k in sorted(pool)]
        if rule == "reserve" and tick >= 81:
            reserved = [i for i in order if jobs[i]["start"] < 81][:2]
            order = reserved + [i for i in order if i not in reserved]
        assert picks == order[:limit], (rule, signal, tick)
        for i in picks:
            turns[i].append(tick)
            if len(turns[i]) == jobs[i]["work"]:
                feedback.append(len(turns[i]) - predictions[i])
    assert len(feedback) == 126 and log[-1]
    return turns


assert len(data["summary"]) == len(data["logs"]) == 96
for row in data["summary"]:
    signal, supply, rule = (row[k] for k in ("estimate", "capacity", "policy"))
    key = f"{signal}/{supply}/{rule}"
    caps = spec["slots"][supply]
    assert sum(caps) * 40 == 720
    runs = data["logs"][key]
    if rule in ("fifo", "due", "priority"):
        assert runs == data["logs"][f"exact/{supply}/{rule}"]
    if rule == "correct" and signal == "exact":
        assert runs == data["logs"][f"exact/{supply}/value"]
    if rule == "reserve":
        assert all(
            a[:80] == b[:80]
            for a, b in zip(
                runs, data["logs"][f"{signal}/{supply}/correct"], strict=True
            )
        )
    waits, flows, late, recovery = [], [], [], []
    units = high = standard = residual = 0
    for jobs, log in zip(jobs_list, runs, strict=True):
        hits = audit(jobs, signal, caps, rule, log)
        recovery.append(max(80, max(xs[-1] for xs in hits[:84])) - 80)
        for j, xs in zip(jobs, hits, strict=True):
            assert len(xs) == j["work"]
            t = xs[-1]
            flows.append(t - j["start"] + 1)
            late.append(max(0, t - j["due"]))
            residual += sum(x > 120 for x in xs)
            high += j["high"] and t <= j["due"]
            standard += not j["high"] and t <= j["due"]
            units += max(0, min(12, j["due"] + 12 - t)) * (1 + 3 * j["high"])
            waits.append(xs[0] - j["start"])
            waits.extend(v - u - 1 for u, v in pairwise(xs))
    assert row["median_clear"] == median(recovery) and row["max_clear"] == max(recovery)
    assert (high, standard, high + standard) == (
        row["high_on_time"],
        row["standard_on_time"],
        row["on_time"],
    )
    assert units == row["points_twelfths"] and len(flows) == row["jobs"] == 2520
    assert row["total_late"] == sum(late) and row["zero_credit"] == sum(
        d >= 12 for d in late
    )
    assert row["worst_gap"] == max(waits) and row["p95_flow"] == sorted(flows)[2393]
    assert (
        row["turns_left_120"] == residual
        and row["turns"] == 13440
        and not row["extra_turn_trials"]
    )

# Reprice both schedules independently of the web controls.
for grace, expected in [
    (0, (19, -27)),
    (6, (91, -118)),
    (12, (151, -237)),
    (24, (247, -466)),
]:
    differences = Counter()
    for policy, sign in [("correct", 1), ("value", -1)]:
        for jobs, run in zip(
            jobs_list, data["logs"]["drift/dip/" + policy], strict=True
        ):
            finish = {i: t for t, group in enumerate(run, 1) for i in group}
            for i, job in enumerate(jobs):
                late = finish[i] - job["due"]
                credit = (grace or 1) if late <= 0 else max(0, grace - late)
                differences[job["high"]] += sign * credit
    assert (differences[True], differences[False]) == expected

# Keep estimated lengths fixed while extending a job after its first turn.
# No policy may exploit the hidden duration before observing completion.
jobs = jobs_list[0]
guesses = [forecast(j, "drift") for j in jobs]
for rule in spec["rules"]:
    trace = data["logs"]["drift/dip/" + rule][0]
    i = next(i for group in trace for i in group)
    changed = [dict(j) for j in jobs]
    changed[i]["work"] += 4
    cut = max(t for t, group in enumerate(trace, 1) if i in group)
    assert simulate(changed, guesses, [8, 2, 8], rule)[:cut] == trace[:cut]
    assert simulate(jobs[:84], guesses[:84], [8, 2, 1], rule)[:80] == trace[:80]
print(
    "Replayed 1,920 schedules, checked 241,920 completions, no extra turns or future inputs"
)
