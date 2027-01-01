"""Read-only survey of default-branch history and GitHub releases via gh."""

import argparse
import json
import re
import subprocess
import time
from datetime import UTC, datetime
from pathlib import Path


def repository_slug(value):
    slug = value.removeprefix("https://github.com/")
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", slug):
        raise ValueError(value)
    return slug


def request(slugs, start, end):
    fields = []
    for i, slug in enumerate(slugs):
        owner, name = slug.split("/")
        fields.append(
            f'r{i}:repository(owner:"{owner}", name:"{name}")'
            "{nameWithOwner isArchived isPrivate defaultBranchRef{name target{... on Commit{"
            f'history(first:1,since:"{start}",until:"{end}")'
            "{nodes{oid committedDate messageHeadline url}}}}}"
            "releases(first:20,orderBy:{field:CREATED_AT,direction:DESC})"
            "{nodes{publishedAt tagName url isDraft isPrerelease}}}"
        )
    res = subprocess.run(
        ["gh", "api", "graphql", "-f", "query={" + " ".join(fields) + "}"],
        check=False,  # A missing public repository can produce partial GraphQL data.
        text=True,
        capture_output=True,
        timeout=45,
    )
    reply = json.loads(res.stdout)
    if not reply.get("data") or any(
        err.get("type") != "NOT_FOUND" for err in reply.get("errors", [])
    ):
        raise ValueError(str(reply.get("errors", []))[:300])
    return {slug: reply["data"]["r" + str(i)] for i, slug in enumerate(slugs)}


def collect(slugs, start, end):
    try:
        return request(slugs, start, end)
    except (ValueError, subprocess.TimeoutExpired):
        if len(slugs) == 1:
            time.sleep(2)
            return request(slugs, start, end)
        mid = len(slugs) // 2
        return collect(slugs[:mid], start, end) | collect(slugs[mid:], start, end)


def summarize(slug, data, start, end):
    if not data or data["isPrivate"] or not data["defaultBranchRef"]:
        return {"slug": slug, "available": False}
    branch = data["defaultBranchRef"]
    history = branch["target"]["history"]["nodes"]
    entry = {
        "slug": slug,
        "available": True,
        "canonical": data["nameWithOwner"],
        "archived": data["isArchived"],
        "branch": branch["name"],
    }
    if history:
        commit = history[0]
        if not start <= commit["committedDate"] <= end:
            raise ValueError("Commit outside window for " + slug)
        entry["commit"] = {
            "time": commit["committedDate"],
            "label": commit["oid"][:10],
            "url": commit["url"],
            "subject": commit["messageHeadline"][:180],
        }
    for release in sorted(
        data["releases"]["nodes"], key=lambda r: r["publishedAt"] or "", reverse=True
    ):
        when = release["publishedAt"]
        if not when or release["isDraft"] or not start <= when <= end:
            continue
        kind = "preview" if release["isPrerelease"] else "release"
        entry.setdefault(
            kind, {"time": when, "label": release["tagName"], "url": release["url"]}
        )
    return entry


def build(slugs, end, start=None):
    start = start or end[:4] + "-01-01T00:00:00Z"
    rows = []
    for i in range(0, len(slugs), 10):
        group = slugs[i : i + 10]
        data = collect(group, start, end)
        rows.extend(summarize(slug, data[slug], start, end) for slug in group)
        print("Reviewed", len(rows), "of", len(slugs), flush=True)
    return {"start": start, "end": end, "releaseDepth": 20, "repositories": rows}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("--until", help="UTC inclusive end, YYYY-MM-DDTHH:MM:SSZ")
    args = parser.parse_args()
    now = datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    end = args.until or now
    datetime.strptime(end, "%Y-%m-%dT%H:%M:%SZ")
    if end > now:
        parser.error("End must be in the past")
    projects = json.loads(Path("docs/index.json").read_text())[1]
    slugs = sorted({repository_slug(p["github"]) for p in projects})
    body = build(slugs, end)
    args.out.write_text(json.dumps(body, ensure_ascii=False, indent=2) + "\n")
