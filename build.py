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
assert all(p["stack"] and p["how_to_use"] for p in projects)
assert len({p["github"].lower().rstrip("/") for p in projects}) == 170
assert len(patterns) == 18 and len(projects) == 171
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
