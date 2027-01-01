"""Check design, selector behavior and every published score without an LLM."""

import json
import shutil
import sqlite3
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path("bench").resolve()))
from diversity import TASKS, decisions
from diversity_report import build, records
from repairs import SCHEMA

# A sample tie should keep the first candidate until a probe exposes the bug.
_, _, good = TASKS["latest receipt"]
poor = "SELECT store_id,max(id) FROM orders WHERE status='paid' GROUP BY store_id ORDER BY store_id"
vote, verified, scores = decisions("latest receipt", [{"sql": poor}, {"sql": good}])
assert vote == 0 and verified == 1 and scores[0] < scores[1] == 3
assert decisions("latest receipt", [{"sql": good}] * 4) == (0, 0, [3] * 4)
assert decisions("latest receipt", [{"sql": "invalid"}] * 4) == (0, 0, [0] * 4)

root = Path("docs/diversity")
with tempfile.TemporaryDirectory() as tmp:
    folder = Path(tmp)
    for name in ["protocol.json", "batches.jsonl"]:
        shutil.copyfile(root / name, folder / name)
    results = build(folder)
    assert len(results) == 12
    for r in results:
        assert r["attempts"] == 24
        assert r["passes"] <= r["available"] <= 24
        assert r["passes"] == results[0]["passes"] + r["gained"] - r["lost"]
        assert r["probe_queries"] == (288 if r["method"] == "verified" else 0)
        assert r["turns"] == (24 if r["arm"].startswith("solo") else 96)
        assert (r["p50_ms"] is None) == (r["arm"] in ("solo15", "solo3", "mixed"))
    print("Replaying on SQLite", sqlite3.sqlite_version)
    before = json.loads((root / "analysis.json").read_text())
    after = json.loads((folder / "analysis.json").read_text())
    for arm, group in before["cases"].items():
        for trial, fields in group.items():
            for k, v in fields.items():
                new = after["cases"][arm][trial][k]
                if new != v:
                    print("Difference", arm, trial, k)
                    if k == "misses":
                        for j, (a, b) in enumerate(zip(v, new, strict=True)):
                            if a != b:
                                print("Worker", j + 1, a, b)
                    else:
                        print(v, new)
    assert (root / "summary.csv").read_bytes() == (folder / "summary.csv").read_bytes()
    # An ORDER BY references a field omitted from the CTE. Check the engine's
    # name resolution independently before expecting the recorded Linux variant.
    trace = next(
        r["trace"]
        for r in records(root / "batches.jsonl")
        if (r["arm"], r["task"], r["repeat"]) == ("both", "joint winners", 2)
    )
    sql = trace[1]["sql"]
    db = sqlite3.connect(":memory:")
    try:
        db.executescript(SCHEMA)
        db.execute("EXPLAIN QUERY PLAN " + sql)
    except sqlite3.OperationalError as error:
        if str(error) != "no such column: amount":
            raise
        original = before["cases"]["both"]["joint winners-2"]
        assert original["selected"] == original["verified"] == 0
        assert original["marks"][1] == 2 and original["probes"][1] == 1
        assert original["misses"][1] == {"index": 1, "expected": [], "actual": [[1]]}
        original["marks"][1] = original["probes"][1] = 0
        original["misses"][1] = {"index": 0, "expected": [], "actual": None}
        print("Confirmed the rejected ORDER BY variant on worker 2.")
    finally:
        db.close()
    assert before == after, "Unexpected detailed replay difference"
print("96 batches, 384 fresh replies and all replay decisions verified")
