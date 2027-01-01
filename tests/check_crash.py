"""Independent schedule oracle for simultaneous delivery and process exits."""

import json
import math
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path("bench").resolve()))
from crash_scores import score

root = Path("docs/crash")
source = root / "trials.json"
records = iter(json.loads(source.read_text())["records"])
rules = ["check", "claim", "pending", "key", "both"]
for i in range(5):
    for width in [1, 2, 4, 8]:
        for cut, code in [("clean", 0), ("before", 71), ("between", 72), ("after", 73)]:
            for rule in rules[i:] + rules[:i]:
                r = next(records)
                key = f"{width}-{cut}-{i + 1}"
                assert (
                    r["id"],
                    r["width"],
                    r["rep"],
                    r["cut"],
                    r["exit"],
                    r["rule"],
                ) == (key, width, i + 1, cut, code, rule)
                assert math.isfinite(r["ms"]) and r["ms"] >= 0
                workers = r["workers"]
                keyed = rule in ("key", "both")
                gate = rule in ("pending", "claim", "both")
                admitted = 1 if gate else width
                assert (
                    len(workers) == width
                    and sum(w["admitted"] for w in workers) == admitted
                )
                done = cut in ("clean", "after")
                sends = 0 if cut == "before" else admitted
                initial = min(1, sends) if keyed else sends
                for w in workers:
                    assert w["saw"] == "empty"
                    assert ("send" in w) == (w["admitted"] and cut != "before")
                    assert w.get("confirmed", False) == (done and w["admitted"])
                assert sum(w.get("send") == "commit" for w in workers) == initial
                assert sum(w.get("send") == "reuse" for w in workers) == sends - initial
                state = (
                    ("claimed" if rule == "claim" else "pending") if gate else "empty"
                )
                row = [key, key if keyed else None, "ack " + key]
                assert r["before"] == {
                    "local": "done" if done else state,
                    "rows": [row] * initial,
                }
                retry = not done and rule != "claim"
                new = retry and (not keyed or not initial)
                action = (
                    ("commit" if new else "reuse")
                    if retry
                    else ("none" if cut == "clean" else "skip")
                )
                assert r["recovery"] == action
                assert r["final"] == {
                    "local": "done" if done or retry else state,
                    "rows": [row] * (initial + new),
                }
assert next(records, None) is None
with tempfile.TemporaryDirectory() as tmp:
    table = score(source, Path(tmp))
    assert (Path(tmp) / "scores.csv").read_bytes() == (root / "scores.csv").read_bytes()
assert len(table) == 125
assert [r["confirmed_once"] for r in table[:5]] == [30, 40, 60, 80, 80]
assert [r["sends"] for r in table[:5]] == [265, 60, 100, 265, 100]
assert [r["duplicates"] for r in table[:5]] == [50, 0, 20, 0, 0]
assert table[1]["missing"] == 20 and table[1]["unconfirmed"] == 40
checks = json.loads((root / "matched.json").read_text())
assert len(checks) == 6 and "turn_count_regression" in checks["key vs both"]
print("Verified 400 crash trials, 125 summary rows and matched turn regression")
