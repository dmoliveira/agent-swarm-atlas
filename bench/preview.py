"""Build a local-only copy of the Atlas with a fresh SQL experiment set."""

import argparse
import shutil
import tempfile
from pathlib import Path

from report import report
from selection import export


def build(source, out):
    if out.exists():
        raise FileExistsError("Choose a fresh output folder")
    files = ["model15.jsonl", "model3.jsonl", "race.jsonl"]
    with tempfile.TemporaryDirectory() as temp:
        bundle = Path(temp)
        for name in files:
            shutil.copyfile(source / name, bundle / name)
        models = report(bundle, "models", files[:2])
        race = report(bundle, "race", files[2:])
        for stats, expected in [
            (models, {("1.5B", "direct", 1), ("3B", "direct", 1)}),
            (
                race,
                {
                    ("1.5B", r, n)
                    for r in ["direct", "langgraph", "workflows"]
                    for n in (1, 2, 4)
                },
            ),
        ]:
            if {(r["model"], r["arm"], r["width"]) for r in stats} != expected:
                raise ValueError(
                    "Use the published set of models, frameworks and worker counts"
                )
        export(bundle)
        report(bundle, "models-audit", files[:2], extended=True)
        report(bundle, "race-audit", files[2:], extended=True)
        shutil.copytree("docs", out, ignore=shutil.ignore_patterns("experiments"))
        shutil.copytree(bundle, out / "experiments")
    for file in ["leaderboard", "repairs", "frameworks", "selection"]:
        page = out / (file + ".html")
        page.write_text(
            page.read_text().replace(
                "<main>",
                "<main><p><b>Local replay · your predictions</b> · Only SQL experiment pages use your records. Other sections show the Atlas publication.</p>",
            )
        )
    print("To inspect the comparison run")
    print(f'python3 -m http.server 8765 --bind 127.0.0.1 --directory "{out}"')
    print("http://127.0.0.1:8765/leaderboard.html")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    build(args.source, args.output)
