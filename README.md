![Agent Swarm Atlas — three parallel workers combine their findings into one result](assets/hero.svg)

[![Release 1.0.0](https://img.shields.io/badge/release-v1.0.0-285782)](../../releases/tag/v1.0.0)
[![140 profiles](https://img.shields.io/badge/profiles-140-12695f)](field-guide.md#complete-profiles)
[![79 libraries and SDKs](https://img.shields.io/badge/libraries_%26_SDKs-79-12695f)](swarm-catalog.csv)
[![Python 3.12](https://img.shields.io/badge/examples-Python_3.12-285782)](try_swarms.py)
[![31 December 2026](https://img.shields.io/badge/snapshot-31_Dec_2026-814823)](search-method.md)

# 🐝 Agent Swarm Atlas

**Who owns the answer, which tasks can overlap, and what happens when a worker fails?** Those three questions guide this survey of 140 agent projects across 139 repositories.

[Browse the chronology](field-guide.md#2026-chronology) · [Read the playbook](TECHNIQUES.md) · [Compare results](field-guide.md#what-the-results-establish) · [Release notes](CHANGELOG.md)

## 🧭 Choose a coordination pattern

| What you want | Start with | First check |
|---|---|---|
| A specialist takes over the conversation | [Strands](https://strandsagents.com/docs/api/python/strands.multiagent.swarm/index) or [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/quickstart/) | Which agent returns the final answer? |
| Independent workers run together | [LangGraph](https://github.com/langchain-ai/langgraph) or [Google ADK](https://github.com/google/adk-python) | Can the join handle one late result? |
| A lead assigns and reviews deliverables | [CrewAI](https://github.com/crewAIInc/crewAI) or [Agno](https://github.com/agno-agi/agno) | Can the lead reject an unsupported claim? |
| Coding agents edit in parallel | [Sandcastle](https://github.com/mattpocock/sandcastle) | Can two agents change the same file safely? |
| Study how teams behave | [MASFactory](https://github.com/BUPT-GAMMA/MASFactory) or [OpenCollab](https://github.com/RISE-X-Lab/OpenCollab) | Does a team beat one agent on the same tasks and budget? |

## 🔬 Explore the evidence

**[Download the offline interactive guide](https://github.com/dmoliveira/agent-swarm-atlas/releases/download/v1.0.0/agent-swarms-2026.html)** and open it in a browser. Filter by language, architecture or license, then select up to three profiles for a side-by-side comparison. The HTML includes the data. Following external sources requires a connection.

- **[Full field guide](field-guide.md)** covers authors, companies, license terms, costs, claims, results, follow-up work and usage. Start with the [migration notes](field-guide.md#migrations-and-exclusions) before adopting an older project.
- **[CSV](swarm-catalog.csv) · [JSON](swarm-catalog.json)** contain 45 fields per profile. Use `id` as the key within this snapshot. Two profiles share a repository.
- **[Search record](search-method.md)** documents 21 searches and 819 distinct candidate repositories. Coverage includes projects discovered separately. A dated update establishes activity at that point. Check current maintenance and terms before adoption.

## 🧪 Run three coordination checks

With [uv](https://docs.astral.sh/uv/) installed, run this from the repository root.

```sh
uv run --python 3.12 try_swarms.py
```

The first run downloads dependencies. Scripted replies drive the actual SDKs without API keys or model charges. The checks exercise a Strands handoff, an OpenAI ownership transfer and two LangGraph workers that must overlap before joining. They measure control flow only.

## 📚 How to read the snapshot

Of 37 repositories created in 2026, eight are libraries or SDKs. Four additional package names appeared in older repositories. The remaining 99 profiles cover earlier projects with 2026 updates. A first distribution record can postdate the original launch.

This is a private research collection. The licenses in the catalog belong to the projects surveyed. Free code can still incur inference, hosting and subscription charges.
