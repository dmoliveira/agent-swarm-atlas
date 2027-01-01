"""Refresh the Pages data from the repository root with python3 build.py."""

import csv
import json
import pathlib
import re

import notes


def read(name):
    with open(name + ".csv", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


patterns = read("architecture-map")

projects = json.loads(pathlib.Path("swarm-catalog.json").read_text())
for p in read("additions"):
    projects.append(
        {
            "name": p["project"].split("/")[-1],
            "owner": p["project"].split("/")[0],
            "github": p["github"],
            "license": p["license"],
            "guide": p["guide"],
            "form": "Supplement",
            "pattern": p["pattern"],
            "updated": p["date"],
            "update_link": p["update"],
            "claim": p["trial"],
        }
    )
summaries = {row["key"]: row for row in read("summaries")}
traces = re.findall(
    r"```text\n(.*?)\n```", pathlib.Path("ARCHITECTURES.md").read_text(), re.DOTALL
)
assert len(traces) == len(patterns)
for item in patterns:
    item["trace"] = traces[int(item["id"]) - 1]
    assert int(item["trace"].split()[0]) == int(item["id"])
    info = summaries[item["technique"]]
    item.update(impact=info["impact"], result=info["result"], record=info["record"])
languages = json.loads(pathlib.Path("languages.json").read_text())
names = {
    "jason": "Jason",
    "letta": "Letta",
    "ray": "Ray",
    "rlm": "Recursive Language Models",
    "agentstack": "AgentStack",
    "magentic-ui": "Magentic-UI / MagenticLite",
    "flock": "Flock",
    "markspace": "MarkSpace",
    "mcp_agent_mail": "MCP Agent Mail (Python)",
    "mcp_agent_mail_rust": "MCP Agent Mail (Rust)",
    "openevolve": "OpenEvolve",
    "hatchet": "Hatchet",
    "langflow": "Langflow",
    "trigger.dev": "Trigger.dev",
    "agent-lightning": "Agent Lightning",
    "workflow": "Vercel Workflow",
    "conductor": "Conductor",
    "durabletask-python": "Durable Task Python",
    "meltingpot": "Melting Pot",
    "quorum-cli": "Quorum CLI",
    "routa": "Routa",
}
for item in projects:
    supplement = item["form"] == "Supplement"
    key = item["owner"] + "/" + item["name"] if supplement else item["name"]
    info = summaries[key]
    if supplement:
        if item["name"] == "sdk-python":
            item["name"] = (
                "Temporal Python SDK"
                if item["owner"] == "temporalio"
                else "Restate Python SDK"
            )
        else:
            item["name"] = names.get(item["name"], item["name"])
        item.update(
            stack=languages[key] or "Letta API · Python / TypeScript clients",
            how_to_use=item.pop("claim"),
            follow_up="Check the linked guide against the selected release before adoption.",
            claim=info["claim"],
            achieved=info["result"],
            artifact_date=info["record"],
            artifact_link=info["source"],
            artifact_kind="Source commit"
            if "/commit/" in info["source"]
            else "GitHub release",
        )
    item.update(
        impact=info["impact"], record=item["artifact_date"], result=item["achieved"]
    )
    assert all(
        item[k] for k in ["impact", "record", "result", "claim", "artifact_link"]
    )
review = json.loads(pathlib.Path("catalog-review.json").read_text())
for item in projects:
    if item["form"] == "Supplement":
        item.update(
            review["supplement"][item["github"].removeprefix("https://github.com/")]
        )
projects.extend(review["additions"])
activity = json.loads(pathlib.Path("docs/activity.json").read_text())
events = {r["slug"]: r for r in activity["repositories"]}
assert len(events) == len(activity["repositories"]) == 190
assert len(patterns) == 18 and len(projects) == 191
assert {p["github"].removeprefix("https://github.com/") for p in projects} == set(
    events
)
assert all(
    p[k]
    for p in projects
    for k in (
        "stack",
        "how_to_use",
        "author_team_and_steward",
        "license_link",
        "cost",
        "openness",
        "services",
    )
)
fields = [
    "name",
    "form",
    "stack",
    "pattern",
    "author_team_and_steward",
    "license",
    "license_link",
    "openness",
    "cost",
    "services",
    "pricing_link",
    "github",
    "record",
    "artifact_kind",
    "artifact_link",
    "updated",
    "version",
    "update_link",
    "claim",
    "result",
    "impact",
    "how_to_use",
    "install",
    "guide",
    "follow_up",
]
for k in ("release", "preview", "commit"):
    fields.extend((k + "_date", k + "_url", k + "_label"))
fields.extend(("commit_subject_2027", "checked_through", "review"))
fields.extend(("change_2027", "area_2027", "source_2027", "check_2027"))
for i, p in enumerate(projects):
    p["review"] = "original" if i < 140 else "supplement" if i < 171 else "expansion"
    p["checked_through"] = activity["end"]
    event = events[p["github"].removeprefix("https://github.com/")]
    p["activity_available"] = event["available"]
    for k in ("release", "preview", "commit"):
        entry = event.get(k, {})
        p[k + "_date"] = entry.get("time", "")
        p[k + "_url"] = entry.get("url", "")
        p[k + "_label"] = entry.get("label", "")
    p["commit_subject_2027"] = event.get("commit", {}).get("subject", "")
    if p["form"] == "Library" and any(
        k in event for k in ("release", "preview", "commit")
    ):
        note = review["library_updates"][p["name"]]
        assert note["source"] == event[note["kind"]]["url"]
        for field in ("change", "area", "source", "check"):
            p[field + "_2027"] = note[field]
with open("docs/catalog.csv", "w", encoding="utf-8", newline="") as out:
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(fields)
    for p in sorted(projects, key=lambda p: p["record"], reverse=True):
        values = [str(p.get(k, "") or "") for k in fields]
        writer.writerow(
            [
                "'" + v if v.lstrip().startswith(("=", "+", "-", "@")) else v
                for v in values
            ]
        )
pathlib.Path("docs/index.json").write_text(
    json.dumps([patterns, projects], ensure_ascii=False, separators=(",", ":"))
)

notes.build()

# Keep every comparison attached to one publication and its own metric.
results = json.loads(pathlib.Path("results.json").read_text())
by_id = {int(p["id"]): p for p in patterns}
assert len(results) == len(by_id) and {r["id"] for r in results} == set(by_id)
with open("docs/results.csv", "w", encoding="utf-8", newline="") as out:
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(
        [
            "technique",
            "date",
            "task",
            "metric",
            "method",
            "value",
            "unit",
            "observation",
            "impact",
            "limits",
            "source",
            "location",
        ]
    )
    for r in results:
        p = by_id[r["id"]]
        source = (
            re.sub(r"v\d+$", "", p["url"]) + "v" + str(r["version"])
            if r["version"]
            else p["url"]
        )
        r.update(
            name=p["technique"],
            date=p["record"],
            source=source,
            experiment=p["experiment"],
            demo=p["demo"],
        )
        if "scores" in r:
            assert 0 < r["focus"] < len(r["scores"]) and all(
                0 <= v <= 100 for _, v in r["scores"]
            )
        for name, value in r.get("scores", [("", "")]):
            writer.writerow(
                [
                    r["name"],
                    r["date"],
                    r["task"],
                    r["metric"],
                    name,
                    value,
                    ("%" if r.get("unit") == "pp" else r.get("unit", "")),
                    r.get("observation", ""),
                    r["impact"],
                    r["limit"],
                    source,
                    r["location"],
                ]
            )
pathlib.Path("docs/results.json").write_text(
    json.dumps(results, ensure_ascii=False) + "\n"
)
