"""Refresh public discovery metadata. No generated text is merged into reviewed profiles."""

import argparse
import json
import re
import subprocess
import time
import urllib.request
import xml.etree.ElementTree as ET
from datetime import UTC, datetime
from pathlib import Path

FEED = "https://export.arxiv.org/api/query?search_query=all%3A%22multi-agent%22%20AND%20all%3A%22LLM%22&sortBy=submittedDate&sortOrder=descending&max_results=25"


def papers():
    req = urllib.request.Request(
        FEED,
        headers={
            "User-Agent": "AgentSwarmAtlas/3.0 (+https://github.com/dmoliveira/agent-swarm-atlas)"
        },
    )
    with urllib.request.urlopen(req, timeout=45) as r:
        root = ET.fromstring(r.read(2000000))
    items = {}
    for p in root.findall("{*}entry"):
        key = p.findtext("{*}id").split("/")[-1]
        if not re.fullmatch(r"\d{4}\.\d{4,5}v\d+", key):
            continue
        items[key] = {
            "key": key,
            "date": p.findtext("{*}published")[:10],
            "title": " ".join(p.findtext("{*}title").split()),
            "authors": [a.text for a in p.findall("{*}author/{*}name")],
        }
    if not items:
        raise ValueError("No papers in response")
    return list(items.values())


def repos(slugs):
    result = []
    for start in range(0, len(slugs), 20):
        group = slugs[start : start + 20]
        fields = []
        for i, slug in enumerate(group):
            if not re.fullmatch(r"[\w.-]+/[\w.-]+", slug):
                raise ValueError(slug)
            owner, name = slug.split("/")
            fields.append(
                f'r{i}: repository(owner:"{owner}",name:"{name}")'
                + "{nameWithOwner pushedAt isArchived latestRelease{tagName publishedAt url}}"
            )
        proc = subprocess.run(
            ["gh", "api", "graphql", "-f", "query={" + " ".join(fields) + "}"],
            capture_output=True,
            text=True,
            timeout=60,
            check=False,
        )
        reply = json.loads(proc.stdout)
        if not reply.get("data") or any(
            e.get("type") != "NOT_FOUND" for e in reply.get("errors", [])
        ):
            raise ValueError("Incomplete response")
        for i, slug in enumerate(group):
            item = reply["data"][f"r{i}"]
            result.append({"slug": slug, "metadata": item})
        print("Looked up", len(result), "repositories", flush=True)
    if sum(not r["metadata"] for r in result) > 5:
        raise ValueError("Missing repositories exceed threshold")
    return result


def retry(fn):
    for wait in [0, 5, 15]:
        time.sleep(wait)
        try:
            return fn()
        except (ValueError, ET.ParseError, OSError, subprocess.TimeoutExpired):
            if wait == 15:
                raise


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    path = parser.parse_args().output
    index = json.loads(Path("docs/index.json").read_text())[1]
    slugs = sorted({p["github"].removeprefix("https://github.com/") for p in index})
    result = {
        "schema": 1,
        "papers": retry(papers),
        "repos": retry(lambda: repos(slugs)),
        "updated": datetime.now(UTC).isoformat(timespec="seconds"),
    }
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    tmp.replace(path)


if __name__ == "__main__":
    main()
