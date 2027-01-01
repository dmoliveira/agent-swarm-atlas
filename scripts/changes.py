"""Append one dated interval to the Pages activity feed."""

import argparse
import json
from datetime import UTC, datetime
from pathlib import Path

from activity import build, repository_slug

KINDS = ("release", "preview", "commit")


def interval(start, snapshot):
    end = snapshot["end"]
    if not snapshot["start"] <= start < end:
        raise ValueError("Invalid reporting interval")
    events = []
    missing = []
    seen = set()
    for row in snapshot["repositories"]:
        slug = repository_slug(row["slug"])
        if slug in seen:
            raise ValueError(slug)
        seen.add(slug)
        if not row["available"]:
            missing.append(slug)
            continue
        for kind in KINDS:
            event = row.get(kind)
            if not event or event["time"] <= start:
                continue
            url = event["url"]
            if event["time"] > end or not url.startswith(
                "https://github.com/" + row["canonical"] + "/"
            ):
                raise ValueError(slug)
            events.append({"slug": slug, "kind": kind, **event})
    if not seen or len(missing) > 5:
        raise ValueError("Incomplete repository survey")
    return {
        "start": start,
        "end": end,
        "total": len(seen),
        "missing": missing,
        "events": sorted(events, key=lambda x: x["time"], reverse=True),
    }


def extend(history, snapshot):
    return history + [interval(history[-1]["end"], snapshot)]


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("out", type=Path)
    cli.add_argument("--previous", type=Path)
    args = cli.parse_args()
    fixed = json.loads(Path("docs/changes.json").read_text())
    history = json.loads(args.previous.read_text()) if args.previous else fixed
    if history[: len(fixed)] != fixed:
        raise ValueError("Unexpected history prefix")
    slugs = sorted(
        {
            repository_slug(p["github"])
            for p in json.loads(Path("docs/index.json").read_text())[1]
        }
    )
    now = datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    data = build(slugs, now, start=history[-1]["end"])
    args.out.write_text(
        json.dumps(extend(history, data), ensure_ascii=False, indent=2) + "\n"
    )


if __name__ == "__main__":
    main()
