"""Cross-check each published handoff against independently computed distances."""

import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path("bench").resolve()))
from topology import GRAPHS, WORKERS, observe, retained
from topology_report import BASE, build

with tempfile.TemporaryDirectory() as tmp:
    out = Path(tmp)
    traces, rows = build(out)
    for name in ("summary.csv", "traces.json"):
        assert (out / name).read_bytes() == (BASE / name).read_bytes(), name
assert len(rows) == 132
assert sum(map(len, traces.values())) == 2604


# Floyd-Warshall on each surviving graph. Static routes cannot replan around failures.
def distances(graph, down):
    workers = WORKERS + ("S" if graph == "board" else "")
    dist = {(a, b): 0 if a == b else 99 for a in workers for b in workers}
    for a, b in GRAPHS[graph]:
        if down not in (a, b):
            dist[a, b] = dist[b, a] = 1
    for mid in workers:
        for (a, b), current in dist.items():
            dist[a, b] = min(current, dist[a, mid] + dist[mid, b])
    return dist


for policy, cases in traces.items():
    graph, mode = policy.split("-")
    for down in {c[2] for c in cases}:
        dist = distances(graph, down)
        clean = distances(graph, "-")
        for case, trace in cases.items():
            src, dst, x = case
            if x != down:
                continue
            seen = {src}
            for step in trace:
                assert step and dst not in seen
                for a, b in step:
                    assert a in seen and a != down
                    assert a + b in GRAPHS[graph] or b + a in GRAPHS[graph]
                seen.update(b for _, b in step if b != down)
            expected = dist[src, dst]
            if mode == "direct":
                ideal = cases[src + dst + "-"]
                assert len(ideal) == clean[src, dst]
                assert trace == ideal[: len(trace)]
                expected = (
                    99 if any(step[0][1] == down for step in ideal) else len(ideal)
                )
            for limit in range(1, 7):
                arrival = observe(case, trace, limit)["arrival"]
                assert arrival == (expected if expected <= limit else 0)
                for stale in [1, 2, 3]:
                    assert retained(arrival, limit, stale, True) == bool(arrival)
                    assert retained(arrival, limit, stale, False) == (
                        bool(arrival) and not arrival <= stale <= limit
                    )

assert traces["ring-flood"]["ACB"] == [["AB", "AG"], ["GF"], ["FE"], ["ED"], ["DC"]]
assert traces["ring-direct"]["ACB"] == [["AB"]]
primary = {
    r["policy"]: r for r in rows if r["scenario"] == "offline" and r["rounds"] == 3
}
assert primary["ring-flood"]["messages"] == 742
assert primary["ring-direct"]["messages"] == 364
assert primary["board-open"]["exposure"] == 840
assert primary["board-scoped"]["exposure"] == 0
assert [
    r["delivered"]
    for r in rows
    if r["scenario"] == "offline" and r["policy"] == "ring-flood"
] == [70, 126, 168, 196, 210, 210]
print("Verified 2,604 traces, six deadlines, both memory rules and all 132 summaries")
