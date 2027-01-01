"""Rebuild all routes and test the selector with strictly limited observations."""

import json
import sys
import tempfile
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path("bench").resolve()))
from routing import GATES, POLICIES, decide
from routing_report import build

base = Path("docs/adaptive")
with tempfile.TemporaryDirectory() as tmp:
    out = Path(tmp)
    assert len(build(out)) == 46
    for path in ["summary.csv", "routes.json"]:
        assert (out / path).read_bytes() == (base / path).read_bytes(), path

# Every possible equality pattern for four votes, including invalid replies.
for sequence in product([None, 0, 1, 2, 3], repeat=4):

    def sample(w, sequence=sequence):
        return {"sample": sequence[int(w[1])]}

    _, winner, _ = decide("vote", "strict", sample)
    seen, locked, _ = decide("locked", "strict", sample)
    assert locked == winner
    assert seen == POLICIES["vote"][: len(seen)]

data = json.loads((base / "routes.json").read_text())
paths = data["paths"]
assert len(data["candidates"]) == 24
for key, routes in paths.items():
    name, gate, rotation = key.split("/")
    assert routes.keys() == data["candidates"].keys()
    for trial, run in routes.items():
        pool = data["candidates"][trial]
        read = []

        def fetch(w, read=read, gate=gate, pool=pool):
            read.append(w)
            if gate == "none":
                return {"sample": pool[w]["sample"]}
            return {"probes": pool[w]["probes"][: GATES[gate][0]]}

        route, pick, why = decide(name, gate, fetch, int(rotation))
        assert (route, pick, why) == (run["path"], run["pick"], run["reason"])
        assert read == ([] if name in ("small", "large") else route)
        assert run["tokens"] == sum(pool[w]["input"] + pool[w]["output"] for w in route)
        assert run["passed"] == pool[pick]["passed"]
        assert run["early"] == (len(route) < len(POLICIES[name]))
        if name == "hybrid" and gate in ("strict", "plus"):
            assert paths[f"full/{gate}/{rotation}"][trial]["pick"] == pick

strict = paths["hybrid/strict/0"]
plus = paths["hybrid/plus/0"]
gains = {k for k in strict if plus[k]["passed"] and not strict[k]["passed"]}
assert (
    gains
    == {k for k in strict if strict[k]["skipped_pass"]}
    == {"repeat sales-0", "repeat sales-2"}
)
assert all(plus[k]["passed"] for k in strict if strict[k]["passed"])
assert {k for k, v in paths["large/none/0"].items() if v["passed"]} == {
    k for k, v in paths["escalate/strict/0"].items() if v["passed"]
}
print(
    "Verified 625 vote sequences and 1,104 routes, including the two recovered attempts."
)
