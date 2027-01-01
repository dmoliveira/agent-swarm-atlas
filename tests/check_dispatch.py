"""Recreate all logs. Check capacity, ordering, service gaps and old fixed controls."""

import json
import sys
import tempfile
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path("bench").resolve()))
from dispatch import assignments, schedule
from dispatch_report import BASE, build
from queues import tickets

spec = json.loads((BASE / "protocol.json").read_text())
with tempfile.TemporaryDirectory() as tmp:
    out = Path(tmp)
    data = build(out)
    for file in ["summary.csv", "traces.json"]:
        assert (out / file).read_bytes() == (BASE / file).read_bytes(), file

# Carry fixed controls across releases, independently of the new assignments.
old = json.loads((BASE.parent / "queues/protocol.json").read_text())
archive = json.loads((BASE.parent / "queues/traces.json").read_text())["traces"]
assert not set(old["seeds"]) & set(spec["seeds"])
for policy in ["deadline", "shortest"]:
    for gap in old["gaps"]:
        for cap in old["budgets"]:
            logs = archive[f"{gap}/{cap}/{policy}/1"]
            for jobs, log in zip(old["workloads"], logs, strict=True):
                trace = schedule(tickets(jobs, gap), [cap] * 150, policy)
                assert [
                    "".join(old["symbols"][i] for i in batch) for batch in trace["sent"]
                ] == [s.split(":")[1] for s in log.split()]


def audit(jobs, cap, policy, log):
    # Keep per-ticket message queues. Verify the transmitted prefix and pressure rule.
    sizes = [[12] * (len(j["path"]) - 1) + [6] * (len(j["path"]) - 1) for j in jobs]
    release = [j["release"] for j in jobs]
    due = [j["deadline"] for j in jobs]
    ready = release.copy()
    longest = [0] * len(jobs)
    sent = 0
    assists = []
    for t, (batch, mode) in enumerate(zip(log["sent"], log["modes"], strict=True), 1):
        budget = cap[t - 1] if t <= 96 else 48
        active = [i for i, x in enumerate(sizes) if x and ready[i] <= t]
        if not active:
            assert not batch and mode == "-"
            continue
        live = [i for i in active if t + len(sizes[i]) - 1 <= due[i]]
        fixed = {"deadline": "D", "shortest": "S", "slack": "L"}
        if policy in fixed:
            live = active
            assert mode == fixed[policy]
        elif not live:
            assert mode == "R"
        elif policy in {"safe_due", "safe_size"}:
            assert mode == ("D" if policy == "safe_due" else "S")
        else:
            volume = Counter()
            for i in live:
                volume[due[i]] += sum(sizes[i])
            need = 0
            overload = False
            for d in sorted(volume):
                need += volume[d]
                overload |= need > budget * (d - t + 1)
            assert mode == ("S" if overload else "D")
        pool = set(live)
        ranked = []
        for i in active:
            rank = due[i]
            if i in pool and mode == "L":
                rank -= len(sizes[i])
            if i in pool and mode == "S":
                rank = sum(sizes[i])
            ranked.append((i not in pool, rank, ready[i], i))
        order = [v[-1] for v in sorted(ranked)]
        protected = [
            (ready[i], i)
            for i in active
            if (policy.startswith("age") and t - ready[i] >= int(policy[3:]))
            or (policy == "overdue" and t % 4 == 0 and due[i] < t)
        ]
        if protected:
            chosen = min(protected)[1]
            order.remove(chosen)
            order.insert(0, chosen)
            assists.append(t)
        assert batch == order[: len(batch)]
        for i in batch:
            cost = sizes[i].pop(0)
            sent += cost
            budget -= cost
            longest[i] = max(longest[i], t - ready[i])
            ready[i] = t + 1
        assert budget >= 0 and (
            len(order) == len(batch) or sizes[order[len(batch)]][0] > budget
        )
    assert assists == log["assists"] and sent == 4536 and not any(sizes)
    totals = Counter()
    for i, j in enumerate(jobs):
        end = ready[i] - 1
        totals["on_time"] += end <= due[i]
        totals["urgent"] += end <= due[i] and j["urgent"]
        totals["long_gaps"] += longest[i] > 12
        totals["total_late"] += max(0, end - due[i])
        for tick in [32, 64, 96]:
            totals[f"backlog{tick}"] += release[i] <= tick < end
    return totals, max(longest)


assert len(data["summary"]) == len(data["logs"]) == 100
all_jobs = {k: assignments(spec, k) for k in spec["gaps"]}
for row in data["summary"]:
    a, c, p = row["arrival"], row["capacity"], row["policy"]
    cap = spec["capacities"][c]
    assert len(cap) == 96 and sum(cap) == 4608
    totals = Counter()
    worst = 0
    for jobs, log in zip(all_jobs[a], data["logs"][f"{a}/{c}/{p}"], strict=True):
        counts, gap = audit(jobs, cap, p, log)
        totals.update(counts)
        worst = max(worst, gap)
    assert all(row[k] == v for k, v in totals.items())
    assert row["worst_gap"] == worst and row["extra_turn_trials"] == 0
    assert row["urgent"] + row["routine"] == row["on_time"]

# A different future supply or a deleted future cohort cannot alter the prefix.
for p in spec["policies"]:
    trace = data["logs"]["burst/dip/" + p][0]
    other = schedule(all_jobs["burst"][0][:42], [60] * 32 + [24] * 80, p)
    for field in ["sent", "modes"]:
        assert other[field][:32] == trace[field][:32]
print(
    "Verified 216 previous schedules and 1,200 new runs including all 151,200 ticket completions."
)
