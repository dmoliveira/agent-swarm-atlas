"""Replay fixed worker proposals through two file policies in disposable Git trees."""

import csv
import itertools
import json
import random
import subprocess
import tempfile
from pathlib import Path

from run import TASKS, workspace

folder = Path(__file__).resolve().parents[1] / "docs/runs"


def git(path, *args):
    return subprocess.run(
        [
            "git",
            "-C",
            path,
            "-c",
            "user.name=Atlas",
            "-c",
            "user.email=atlas@example.org",
            *args,
        ],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()


def replay(r, layout):
    i = next(i for i, t in enumerate(TASKS) if t[0] == r["task"])
    seq = list(itertools.product([1, 2], repeat=2))
    random.Random(2027 + r["repeat"] * 100 + i).shuffle(seq)
    edits = []
    for n, worker in enumerate(r["trace"]):
        p = TASKS[i][n + 1]
        edits.append(
            "def " + p[0] + "(x): return " + p[seq["ABCD".index(worker["reply"])][n]]
        )
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        base = workspace(root)
        files = ["module.py"] * 2 if layout == "shared" else ["a.py", "b.py"]
        initial = ["# placeholder 0", "# placeholder 1"]
        for name in set(files):
            (base / name).write_text(
                "\n".join(line for j, line in enumerate(initial) if files[j] == name)
                + "\n"
            )
        git(base, "add", ".")
        git(base, "commit", "-qm", "fixtures")
        head = git(base, "rev-parse", "HEAD")
        for n in range(2):
            git(root / str(n), "checkout", "-q", head)
        merged = []
        for n in range(2):
            path = root / str(n)
            file = path / files[n]
            text = file.read_text().replace(initial[n], edits[n])
            file.write_text(text)
            (base / files[n]).write_text(text)
            git(path, "commit", "-qam", "apply fixed proposal")
            merged.append(git(path, "rev-parse", "HEAD"))
        direct = "".join((base / name).read_text() for name in set(files))
        proc = subprocess.run(
            ["git", "-C", base, "merge-tree", "--write-tree", *merged],
            check=False,
            capture_output=True,
            text=True,
        )
        if proc.returncode not in [0, 1]:
            raise RuntimeError(proc.stderr)
        tree = proc.stdout.splitlines()[0]
        combined = "".join(git(base, "show", tree + ":" + name) for name in set(files))
        return {
            "task": r["task"],
            "repeat": r["repeat"],
            "layout": layout,
            "naive_edits_kept": sum(line in direct for line in edits),
            "conflict": proc.returncode,
            "clean_edits_kept": sum(line in combined for line in edits)
            if not proc.returncode
            else "",
        }


with open(folder / "replay.csv", "w") as f:
    rows = [
        replay(r, l)
        for r in map(json.loads, (folder / "local.jsonl").read_text().splitlines())
        if r["arm"] == "peers"
        for l in ["separate", "shared"]
    ]
    writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    print(len(rows), sum(row["conflict"] for row in rows))
