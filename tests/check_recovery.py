"""Replay the release and audit paths, byte accounting and endpoint semantics."""

import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path("bench").resolve()))
from recovery import ACK, CAPS, FORMATS, LIMITS, POLICIES, RESERVES, SCENARIOS, payload
from recovery_report import BASE, build

with tempfile.TemporaryDirectory() as tmp:
    out = Path(tmp)
    data = build(out)
    for name in ["summary.csv", "traces.json"]:
        assert (out / name).read_bytes() == (BASE / name).read_bytes(), name

assert (
    data["expected"]
    == data["outcomes"]["tuple"]
    == data["outcomes"]["record"]
    == [6, 6, 4]
)
assert data["outcomes"]["lossy"] == [6, 6, 6]
assert len(data["summary"]) == 540
assert sum(map(len, data["index"].values())) == 17640
assert json.loads(ACK) == [42, 2]
for fmt, n in zip(FORMATS, [67, 12, 10], strict=True):
    assert {len(payload(fmt, h).encode()) for h in RESERVES} == {n}


def follow(case, mode, fmt, policy, cap, events):
    src, dst, down = case
    # Derive the two arcs directly from modular distance, independent of route().
    clockwise = (ord(dst) - ord(src)) % 7
    distance = min(clockwise, 7 - clockwise)
    step = 1 if clockwise == distance else -1
    first_backup = {
        "single": 99,
        "parallel": 1,
        "hedge": 3,
        "timeout": 2 * distance + 1,
    }[policy]
    arrivals = []
    receipts = []
    spent = 0
    previous = (0, 0, 0)
    lost = False
    for t, lane, kind, link, status, cost in events:
        primary = lane == "primary"
        ack = kind == "ack"
        order = (t, not ack, not primary)
        assert previous < order
        previous = order
        start = 1 if primary else first_backup
        hops = distance if primary else 7 - distance
        assert 0 < t <= 14
        offset = t - start - hops * ack
        assert 0 <= offset < hops
        direction = step * (1 if primary else -1) * (-1 if ack else 1)
        pos = ord(dst if ack else src) - 65
        assert link == "".join(
            chr(65 + (pos + direction * j) % 7) for j in [offset, offset + 1]
        )
        if ack:
            assert start + hops - 1 in arrivals
        length = 6 if ack else {"record": 67, "tuple": 12, "lossy": 10}[fmt]
        if spent + length > cap:
            assert status == "blocked" and not cost
            continue
        assert cost == length
        spent += cost
        assert link[0] != down
        if link[1] == down:
            assert status == "offline"
        elif ack and mode == "lost" and not lost:
            assert status == "lost"
            lost = True
        elif offset < hops - 1:
            assert status == "relay"
        elif ack:
            assert status == "confirmed"
            receipts.append(t)
        else:
            assert status == "delivered"
            arrivals.append(t)
    launched = any(e[1] == "backup" for e in events)
    assert launched == (
        first_backup <= 14 and not any(t < first_backup for t in receipts)
    )
    assert spent <= cap
    if cap == max(CAPS):
        assert bool(arrivals) == (
            policy != "single"
            or mode != "offline"
            or not any(e[4] == "offline" for e in events)
        )
        assert bool(receipts) == (
            bool(arrivals) and (mode != "lost" or policy != "single")
        )
    return arrivals


older = json.loads((BASE.parent / "topology/traces.json").read_text())["traces"]
for mode, cases in SCENARIOS.items():
    for fmt in FORMATS:
        for policy in POLICIES:
            for cap in CAPS:
                key = f"{mode}/{cap}/{fmt}/{policy}"
                for case, ref in zip(cases, data["index"][key], strict=True):
                    arrivals = follow(case, mode, fmt, policy, cap, data["events"][ref])
                    if (
                        mode == "lost"
                        or cap != max(CAPS)
                        or policy not in {"single", "parallel"}
                    ):
                        continue
                    prior = older[
                        "ring-direct" if policy == "single" else "ring-flood"
                    ][case]
                    for limit in [3, 5]:
                        was_delivered = any(
                            link[1] == case[1]
                            for batch in prior[:limit]
                            for link in batch
                        )
                        assert was_delivered == any(t <= limit for t in arrivals)

for row in data["summary"]:
    assert row["deadline"] in LIMITS
    assert row["confirmed"] <= row["delivered"] <= row["cases"]
    assert row["correct"] + row["incorrect"] == 3 * row["delivered"]
    assert row["verified"] == row["confirmed"] * (2 if row["format"] == "lossy" else 3)
primary = [
    (r["delivered"], r["confirmed"], r["bytes"])
    for r in data["summary"]
    if (r["scenario"], r["cap"], r["deadline"], r["format"])
    == ("offline", 128, 10, "tuple")
]
assert primary == [
    (168, 168, 6216),
    (210, 210, 14700),
    (210, 196, 12012),
    (210, 168, 8484),
]
print(
    "17,640 transport runs, 540 summaries, receipt timing and v3.4 ring outcomes verified"
)
