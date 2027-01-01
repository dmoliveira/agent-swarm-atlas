"""Verify both captures without executing SDKs or making network requests."""

import json
import math
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path("bench/bridge").resolve()))
from score_receipts import score

folder = Path("docs/receipts")
cases = ["clean", "before", "after", "stale", "pending", "reset", "twice"]
for name, policies in [
    ("trials", ["stop", "resend", "lookup", "late", "memory", "sqlite"]),
    ("follow", ["sqlite", "first", "last"]),
]:
    run = json.loads((folder / (name + ".json")).read_text())
    assert run["environment"]["python_sdk"] == "1.4.1"
    assert run["environment"]["js_sdk"] == "1.3.0"
    records = iter(run["records"])
    for rep in range(6):
        start = rep % len(policies)
        for case in cases:
            for policy in policies[start:] + policies[:start]:
                r = next(records)
                uid = f"{case}-{rep + 1}"
                assert (r["id"], r["policy"], r["repeat"], r["case"]) == (
                    uid,
                    policy,
                    rep + 1,
                    case,
                )
                assert math.isfinite(r["ms"]) and r["ms"] >= 0
                # Independent schedule oracle. No query or effect reads from the capture.
                stable = policy in ("sqlite", "first", "last")
                memory = policy == "memory"
                keyed = stable or memory
                events = ["keyed" if keyed else "send"]
                events.append(
                    {"before": "refused", "pending": "queue"}.get(case, "commit")
                )
                if case == "reset":
                    events.append("reset")
                events.append("reply" if case == "clean" else "503")
                retry = case != "clean" and policy != "stop"
                if retry and policy in ("lookup", "first"):
                    retry = case in ("before", "stale", "pending")
                    events.append("miss" if retry else "hit")
                if retry:
                    events.append("keyed" if keyed or policy == "late" else "send")
                    if stable and case not in ("before", "pending"):
                        events.append("stored")
                    elif memory and case in ("after", "stale", "twice"):
                        events.append("cached")
                    else:
                        events.append("commit")
                    events.append("503" if case == "twice" else "reply")
                    if case == "twice" and policy == "last":
                        events.append("hit")
                if case == "pending":
                    events.extend(
                        [
                            "settle",
                            ("stored" if stable else "cached") if keyed else "commit",
                        ]
                    )
                assert events == r["events"], r
                assert len(r["sends"]) == 1 + retry
                for index, msg in enumerate(r["sends"], 1):
                    token = uid if keyed or (policy == "late" and index == 2) else None
                    assert msg == {
                        "message": uid + "-" + str(index),
                        "operation": {"ticket": uid, "key": token},
                    }
                assert r["rows"] == [[uid, "ack " + uid]] * events.count("commit")
                assert r["reply"] == (
                    "ack " + uid if "reply" in events or "hit" in events else ""
                )
    assert next(records, None) is None
with TemporaryDirectory() as tmp:
    rows = score(folder, Path(tmp))
    assert (Path(tmp) / "scores.csv").read_bytes() == (
        folder / "scores.csv"
    ).read_bytes()
assert [x["confirmed_once"] for x in rows] == [6, 12, 30, 12, 30, 36, 36, 42, 42]
assert [x["duplicate"] for x in rows] == [0, 30, 12, 30, 6, 0, 0, 0, 0]
assert rows[1]["false_success"] == 24
assert [x["turns"] for x in rows[-3:]] == [78, 96, 84]
assert [x["extra_at_equal_or_better"] for x in rows] == [0, 0, 18, 0, 0, 0, 0, 18, 6]
checks = json.loads((folder / "matched.json").read_text())
assert len(checks) == 8
assert "turn_count_regression" in checks["follow first vs last"]
print(
    "Verified 252 initial and 126 follow-up A2A trials, nine summaries and matched flags"
)
