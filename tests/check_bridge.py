"""Replay the complete cross-language capture offline without installing the SDKs."""

import json
import math
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path("bench/bridge").resolve()))
from report import report

base = Path("docs/bridge")
source = base / "requests.json"
data = json.loads(source.read_text())
assert data["environment"]["js_sdk"] == "1.3.0"
assert data["environment"]["python_sdk"] == "1.4.1"
assert len(data["records"]) == 2304
stream = iter(data["records"])
policies = ["always", "reuse", "four", "retry"]
for rep in range(1, 5):
    order = policies[rep - 1 :] + policies[: rep - 1]
    for move in range(12):
        for policy in order:
            cached = None
            for ticket in range(1, 13):
                row = next(stream)
                key = f"case-{move}-{rep}-{ticket}"
                assert row["id"] == key and row["policy"] == policy
                assert (row["move"], row["repeat"], row["ticket"]) == (
                    move,
                    rep,
                    ticket,
                )
                assert math.isfinite(row["ms"]) and row["ms"] >= 0
                current = "b" if move and ticket > move else "a"
                events = []
                if (
                    cached is None
                    or policy == "always"
                    or (policy == "four" and ticket in (5, 9))
                ):
                    events.append("card")
                    cached = current
                if cached != current:
                    events.append("410")
                    if policy == "retry":
                        events.append("card")
                        cached = current
                delivered = cached == current
                if delivered:
                    events.append(current)
                assert row["events"] == events, row
                assert row["executed"] == ([key] if delivered else [])
                assert row["reply"] == ("ack " + key if delivered else "")
                assert row["error"] == ("" if delivered else "retired")
assert next(stream, None) is None
with tempfile.TemporaryDirectory() as tmp:
    report(source, Path(tmp))
    for name in ("summary.json", "summary.csv"):
        assert (base / name).read_bytes() == (Path(tmp) / name).read_bytes()
rows = json.loads((base / "summary.json").read_text())["rows"]
assert [(r["received"], r["http"]) for r in rows] == [
    (528, 1056),
    (264, 572),
    (456, 660),
    (528, 660),
    (48, 96),
    (48, 52),
    (48, 60),
    (48, 52),
]
assert [r["extra_turns_equal_or_better"] for r in rows] == [0, 0, 0, 44, 0, 0, 0, 0]
checks = json.loads((base / "efficiency.json").read_text())
assert len(checks) == 8
assert "turn_count_regression" in checks["moving retry vs always"]
assert "accuracy_regression" in checks["moving four vs always"]
print("Replayed 2,304 A2A tickets, execution counts and eight summary rows")
