"""Reproduce report CSVs from saved predictions without inference."""

import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path("bench").resolve()))
from repairs import CASES, TASKS, grade, query
from report import report

for task, (_, bad, good) in TASKS.items():
    assert all(grade(task, good)) and not all(grade(task, bad))
assert query("DELETE FROM orders", CASES[0]) is None
assert query("SELECT 1; SELECT 2", CASES[0]) is None
base = Path("docs/experiments")
configs = [
    (
        "models",
        ["model15.jsonl", "model3.jsonl"],
        {("1.5B", "direct", 1), ("3B", "direct", 1)},
    )
]
if Path("docs/frameworks.html").exists():
    configs.append(
        (
            "race",
            ["race.jsonl"],
            {
                ("1.5B", arm, width)
                for arm in ["direct", "workflows", "langgraph"]
                for width in (1, 2, 4)
            },
        )
    )
with tempfile.TemporaryDirectory() as tmp:
    folder = Path(tmp)
    for name, files, expected in configs:
        for file in files:
            (folder / file).write_bytes((base / file).read_bytes())
        stats = report(folder, name, files)
        assert {(s["model"], s["arm"], s["width"]) for s in stats} == expected
        for file in ["tasks.json", name + ".csv"]:
            assert (folder / file).read_bytes() == (base / file).read_bytes()
        print(name, sum(s["trials"] for s in stats), "verified")

    from selection import export

    data = export(folder)
    assert data["expected"]["latest receipt"] == ((1, 2), (2, 6))
    assert (folder / "selection.json").read_bytes() == (
        base / "selection.json"
    ).read_bytes()
    assert (
        sum(
            len(r["checks"]) for key in ("model15", "model3", "race") for r in data[key]
        )
        == 552
    )
    for name, files, _ in configs:
        checked = report(folder, name + "-audit", files, extended=True)
        assert (folder / (name + "-audit.csv")).read_bytes() == (
            base / (name + "-audit.csv")
        ).read_bytes()
        if name == "models":
            assert [r["passed"] for r in checked] == [1, 3]
    print("552 candidate replays verified")

# Recompute selection from saved SQL, keeping the four scoring inputs separate.
import subprocess
subprocess.run([sys.executable, "bench/verification.py", "--check"], check=True)
print("96 verification settings verified")
