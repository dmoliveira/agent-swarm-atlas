"""Audit the dated GitHub interval and boundary handling offline."""

import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path("scripts").resolve()))
from changes import extend, interval


def read(name):
    return json.loads(Path("docs", name + ".json").read_text())


old = read("activity")
snapshot = read("activity-1100")
history = read("changes")
assert history == [interval(old["end"], snapshot)]
first = history[0]
assert first["total"] == 190 and first["missing"] == []
events = first["events"]
assert Counter(e["kind"] for e in events) == {"commit": 22, "release": 3, "preview": 1}
assert len({e["slug"] for e in events}) == 23
assert len({e["url"] for e in events}) == 26
page = Path("docs/changes.html").read_text()
for e in events:
    assert old["end"] < e["time"] <= snapshot["end"]
    if e["kind"] == "release":
        assert e["url"] in page


def active(sample):
    return {
        r["slug"]
        for r in sample["repositories"]
        if {"commit", "preview", "release"} & r.keys()
    }


assert len(active(snapshot)) == 47
assert active(snapshot) - active(old) == {"swarm-agent/swarm"}
assert {r["slug"] for r in old["repositories"]} == {
    r["slug"] for r in snapshot["repositories"]
}
# Events exactly at the previous cutoff belong to the earlier interval.
next_day = "2027-01-02T00:00:00Z"
fixture = {
    "start": first["end"],
    "end": next_day,
    "repositories": [
        {
            "slug": "test/example",
            "canonical": "test/example",
            "available": True,
            "release": {
                "time": first["end"],
                "url": "https://github.com/test/example/releases/tag/v1",
            },
            "commit": {
                "time": next_day,
                "url": "https://github.com/test/example/commit/abc",
            },
        },
        {"slug": "test/hidden", "available": False},
    ],
}
new = extend(history, fixture)
assert len(new) == 2 and new[:-1] == history
assert new[-1]["missing"] == ["test/hidden"]
assert [r["kind"] for r in new[-1]["events"]] == ["commit"]
for wrong in [first["end"], "2027-01-01T10:00:00Z"]:
    try:
        extend(history, {**fixture, "end": wrong})
    except ValueError:
        continue
    raise AssertionError("Backwards clock accepted")
print("Verified repository changes, release links and interval boundaries")
