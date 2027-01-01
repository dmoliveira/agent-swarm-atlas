"""Replay all assignments and audit the exported admission and service logs."""

import json
import sys
import tempfile
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path("bench").resolve()))
from queues_report import BASE, build

spec = json.loads((BASE / "protocol.json").read_text())
with tempfile.TemporaryDirectory() as tmp:
    out = Path(tmp)
    data = build(out)
    for file in ["traces.json", "summary.csv"]:
        assert (out / file).read_bytes() == (BASE / file).read_bytes(), file

codes = spec["symbols"]
assert len(data["traces"]) == len(data["summary"]) == 216
assert len(spec["workloads"]) == 12
for jobs in spec["workloads"]:
    assert len({(j["path"][0], j["path"][-1]) for j in jobs}) == 42
    assert len({(j["path"][0], j["urgent"], len(j["path"])) for j in jobs}) == 42
    assert len({(j["path"][0], j["wave"]) for j in jobs}) == 42


def audit(jobs, log, gap, cap, window):
    # Independent queue conservation check. Only the first waiting hop can run.
    release = {s: 1 + gap * j["wave"] for s, j in zip(codes, jobs, strict=True)}
    sizes = {
        s: [12] * (len(j["path"]) - 1) + [6] * (len(j["path"]) - 1)
        for s, j in zip(codes, jobs, strict=True)
    }
    urgent = {s: j["urgent"] for s, j in zip(codes, jobs, strict=True)}
    deadline = {s: release[s] + len(sizes[s]) + (4 if urgent[s] else 21) for s in codes}
    done = {}
    backlog = ""
    before = after = peak = spent = 0
    for tick, event in enumerate(log.split(), 1):
        entered, sent = event.split(":")
        backlog += entered
        assert len(set(backlog)) == len(backlog) and backlog.startswith(sent)
        assert all(sizes[s] and release[s] <= tick for s in backlog)
        ready = sum(start <= tick for start in release.values()) - len(done)
        assert len(backlog) <= ready
        if window == 0:
            assert len(backlog) == ready
        queued = sum(sizes[s][0] for s in backlog)
        assert not window or queued <= cap * window
        peak = max(peak, queued)
        before += ready - len(backlog)
        after += len(backlog) - len(sent)
        remaining = cap
        for s in sent:
            remaining -= sizes[s].pop(0)
            if not sizes[s]:
                done[s] = tick
        backlog = backlog[len(sent) :]
        assert remaining >= 0 and (not backlog or sizes[backlog[0]][0] > remaining)
        spent += cap - remaining
    assert not backlog and len(done) == 42 and spent == 1512
    assert sum(done[s] - release[s] + 1 for s in codes) == before + after + 168
    passed = [s for s in codes if done[s] <= deadline[s]]
    return Counter(
        on_time=len(passed),
        urgent=sum(urgent[s] for s in passed),
        before=before,
        after=after,
        rounds=len(log.split()),
        bytes=spent,
    ), peak


for row in data["summary"]:
    key = "/".join(str(row[k]) for k in ["gap", "budget", "policy", "window"])
    total = Counter()
    peak = 0
    for jobs, log in zip(spec["workloads"], data["traces"][key], strict=True):
        counts, high = audit(jobs, log, row["gap"], row["budget"], row["window"])
        total.update(counts)
        peak = max(peak, high)
    assert all(row[k] == v for k, v in total.items())
    assert peak == row["peak"] and row["extra_turn_trials"] == 0
    assert row["urgent"] + row["routine"] == row["on_time"]
    if row["window"] == 1:
        assert row["after"] == 0
    if row["window"] == 0:
        assert row["before"] == 0
print("Replayed 2,592 schedules and independently checked 108,864 ticket completions.")
