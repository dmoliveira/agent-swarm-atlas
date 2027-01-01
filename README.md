[![Agent Swarm Atlas · 2027 field guide](docs/assets/cover.png)](https://dmoliveira.github.io/agent-swarm-atlas/)

**[Open the interactive atlas ↗](https://dmoliveira.github.io/agent-swarm-atlas/)** &nbsp; · &nbsp; [Software directory](https://dmoliveira.github.io/agent-swarm-atlas/#software) &nbsp; · &nbsp; [Research papers](https://dmoliveira.github.io/agent-swarm-atlas/#papers)

[![Release 4.0.0](https://img.shields.io/badge/release-v4.0.0-285782)](https://github.com/dmoliveira/agent-swarm-atlas/releases/tag/v4.0.0)
[![171 profiles](https://img.shields.io/badge/profiles-171-12695f)](https://dmoliveira.github.io/agent-swarm-atlas/#software)
[![79 libraries and SDKs](https://img.shields.io/badge/libraries_%26_SDKs-79-12695f)](swarm-catalog.csv)
[![Python 3.12](https://img.shields.io/badge/examples-Python_3.12-285782)](try_swarms.py)
[![31 December 2026](https://img.shields.io/badge/snapshot-31_Dec_2026-814823)](search-method.md)

# 🐝 Agent Swarm Atlas

**Who owns the answer, which tasks can overlap, and what happens when a worker fails?** Those three questions guide this survey of 171 profiles across 170 repositories.

[Browse the chronology](field-guide.md#2026-chronology) · [Read the playbook](TECHNIQUES.md) · [Compare results](field-guide.md#what-the-results-establish) · [Release notes](CHANGELOG.md)

## 🧭 Version 4 · From evidence to architecture

**[Choose a starting design →](https://dmoliveira.github.io/agent-swarm-atlas/guide.html)** Pick a job and the constraint that matters most. Compare three relevant libraries, inspect the evidence and send the graph to Designer. The guide covers six tasks and eleven designs. Start with [a disputed answer](https://dmoliveira.github.io/agent-swarm-atlas/guide.html?task=answers), [a missing receipt](https://dmoliveira.github.io/agent-swarm-atlas/guide.html?task=recovery) or [a stale update](https://dmoliveira.github.io/agent-swarm-atlas/guide.html?task=memory).

**[Should a tool call cut in line?](https://dmoliveira.github.io/agent-swarm-atlas/capacity.html)** With five workers, two tool slots and a one-turn restart cost, protecting ongoing analyses met **535 of 864 deadlines**. Adaptive interruption met **497**. Compared with the same launch priority and no interruption, Adaptive gained **seven** and spent **12 extra turns**. [Inspect the five gains from one assignment](https://dmoliveira.github.io/agent-swarm-atlas/capacity.html#case).

| Tool slots | First for deadlines¹ | On time | Impact vs Protected |
| ---: | --- | ---: | ---: |
| [1](https://dmoliveira.github.io/agent-swarm-atlas/capacity.html?limit=1&rule=slice#compare) | Three turns | 386 | +8 |
| [2](https://dmoliveira.github.io/agent-swarm-atlas/capacity.html#compare) | Protected | 535 | 0 |
| [4](https://dmoliveira.github.io/agent-swarm-atlas/capacity.html?limit=4#compare) | Protected | 597 | 0 |
| [36](https://dmoliveira.github.io/agent-swarm-atlas/capacity.html?limit=36#compare) | Guarded launch and Adaptive | 721 | +3 |

¹ Sample order, one turn to resume. Waits adapted from [SyFI TraceLab](https://github.com/uw-syfi/TraceLab/releases/tag/v0.0.2), Kan Zhu et al., [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The assignments and deadlines are synthetic. The scheduling comparison uses observed simulation results. The designs and library shortlists are editorial choices.

[Compare all 36 settings](https://dmoliveira.github.io/agent-swarm-atlas/capacity.html#sweep) · [Read the study](bench/CAPACITY.md) · [Search 46 follow-up studies](https://dmoliveira.github.io/agent-swarm-atlas/results.html?view=table#research) · [Download the data](https://github.com/dmoliveira/agent-swarm-atlas/releases/tag/v4.0.0)

<details>
<summary>Earlier workbench findings</summary>

**Restart costs** · [What does a restart cost?](https://dmoliveira.github.io/agent-swarm-atlas/workflows.html) Follow an analysis and a tool call in parallel. Protecting the analysis from interruption met **138 more deadlines** out of 864 with a one-turn setup cost. It met **eight fewer** with free restarts. The new simulation uses timing distributions adapted from [SyFI TraceLab v0.0.2](https://github.com/uw-syfi/TraceLab/releases/tag/v0.0.2) by Kan Zhu et al. under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

[Inspect the workflow study](bench/WORKFLOWS.md) · [Replay one lost deadline](https://dmoliveira.github.io/agent-swarm-atlas/workflows.html?batch=17&job=29&round=55#trace)

**Forecast errors** · [What is a late result worth?](https://dmoliveira.github.io/agent-swarm-atlas/value.html) Correcting forecasts from recently completed jobs gained **19 high-value deadlines** and lost **27 standard deadlines** on balance during a simulated capacity dip. Move the value slider to see why the preferred order changes at about 1.57×. Follow an individual job or check how the result changes across twelve settings. [Read the study](bench/VALUE.md).

**Adaptive scheduling** · [Open the Dispatch lab](https://dmoliveira.github.io/agent-swarm-atlas/dispatch.html). During a burst and a capacity drop, prioritizing deadlines that were still reachable delivered **1,272 of 1,512** receipts on time. Switching automatically between deadline and size order delivered **1,222**. Giving long-waiting tickets a turn after 12 rounds cut the worst pause from 70 rounds to 37, at the cost of 35 more missed deadlines. [Read the simulation report](bench/DISPATCH.md).

**Shared capacity** · [Explore the queue lab](https://dmoliveira.github.io/agent-swarm-atlas/queues.html). Under the main simulated load, limiting earliest-deadline admission to one round raised on-time completions from 283 to 495 of 504. P95 slowdown rose from 7× to 9×. Halving capacity changed the preferred schedule. [See the matched comparisons](bench/QUEUES.md).

**Rerouting** · [Replay a lost receipt](https://dmoliveira.github.io/agent-swarm-atlas/recovery.html) and compare 12 ways to send a stock update. At ten rounds, waiting for a timeout delivered all 210 updates but returned 168 receipts. Both paths sent immediately returned all 210. At fourteen rounds timeout matched that result using 35.4% fewer bytes. See the [fixed assumptions and results](bench/RECOVERY.md).

**Communication and memory** · The [communication lab](https://dmoliveira.github.io/agent-swarm-atlas/topology.html) traces a single fact through seven workers. With a relay offline, a two-way ring and a fixed ring both delivered 168 of 210 updates by round three. By round five, the two-way ring delivered all 210. [Review the design and limits](bench/TOPOLOGY.md) before applying this simulation to a live system.

**Adaptive routing** · Locking a decided vote saved 11 of 96 calls while preserving all 24 selections. Ten of the 11 early winners still failed. [Follow one SQL repair](https://dmoliveira.github.io/agent-swarm-atlas/adaptive.html?policy=hybrid&gate=strict&trial=repeat+sales-0#decision) to see how a fourth check changed the answer. The [replay study](bench/ROUTING.md) uses 216 archived replies on eight synthetic tickets and 24 new test databases. Token counts describe sequential replay. Live time and dollar costs remain unknown.

</details>

| Explore | What you can do |
| --- | --- |
| [Architecture guide](https://dmoliveira.github.io/agent-swarm-atlas/guide.html) | Turn a constraint into a graph, a shortlist and a testable plan. |
| [Concurrency lab](https://dmoliveira.github.io/agent-swarm-atlas/capacity.html) | Compare seven rules, four tool limits, three restart costs and three orders of the same waits. |
| [Workflow lab](https://dmoliveira.github.io/agent-swarm-atlas/workflows.html) | Trace parallel branches, inspect tool returns and compare the cost of restarting interrupted work. |
| [Value lab](https://dmoliveira.github.io/agent-swarm-atlas/value.html) | Reprice late work, check forecast errors and see which jobs pay for earlier recovery. |
| [Dispatch lab](https://dmoliveira.github.io/agent-swarm-atlas/dispatch.html) | Compare ten scheduling rules as capacity changes. Inspect priority switches, long pauses and late receipts by round. |
| [Queue lab](https://dmoliveira.github.io/agent-swarm-atlas/queues.html) | Compare eight scheduling rules and three admission limits. Trace tickets that gained or lost. |
| [Retry lab](https://dmoliveira.github.io/agent-swarm-atlas/recovery.html) | Compare backup schedules, packet sizes, late receipts and allocation errors. |
| [Communication & memory](https://dmoliveira.github.io/agent-swarm-atlas/topology.html) | Compare ten policies, follow missed handoffs and replay a stale cache write. |
| [Adaptive routing](https://dmoliveira.github.io/agent-swarm-atlas/adaptive.html) | Replay nine policies, rotate workers and see when a skipped reply could have passed. |
| [Diversity & verification](https://dmoliveira.github.io/agent-swarm-atlas/diversity.html) | Compare job titles, solving methods, a model mix and verification with labeled examples. |
| [Research radar](https://dmoliveira.github.io/agent-swarm-atlas/radar.html) | Review fresh arXiv submissions and GitHub activity, separately from the curated catalog. |
| [SQL repair lab](https://dmoliveira.github.io/agent-swarm-atlas/repairs.html) | Inspect 48 single-worker attempts across two Qwen2.5 Coder sizes. |
| [Vote audit](https://dmoliveira.github.io/agent-swarm-atlas/selection.html) | See which workers generated a passing query and why a vote kept or discarded it. |
| [Framework trials](https://dmoliveira.github.io/agent-swarm-atlas/frameworks.html) | Compare 216 matched runs of direct Python, LangGraph and LlamaIndex Workflows. |
| [Leaderboard](https://dmoliveira.github.io/agent-swarm-atlas/leaderboard.html) | Rank configurations by reliability, unseen checks, tail latency, tokens and estimated cost. |
| [Architecture designer](https://dmoliveira.github.io/agent-swarm-atlas/designer.html) | Create a graph, step through it and save a shareable plan. |

[Run locally](bench/SQL.md) · [Recorded evidence](docs/experiments) · [Refresh workflow](.github/workflows/radar.yml) · [Replay checks](.github/workflows/verify.yml)

**Diversity follow-up.** In [96 fresh batches](bench/DIVERSITY.md), different methods produced passing replies on three attempts. Voting missed all three. Verification recovered one. The mixed replay and solo 3B passed the same three attempts, with roughly four times as many tokens in the mixed replay. [Explore each decision](https://dmoliveira.github.io/agent-swarm-atlas/diversity.html) · [Download the table](docs/diversity/summary.csv).

**Earlier six-check audit.** After adding an out-of-order receipt, 3B passed **3 of 24** attempts and 1.5B passed **1 of 24**. Both solved one distinct ticket. The original five checks credited two additional 3B replies that used the highest order ID as a proxy for date. The six-check audit replays saved answers and was designed after inspection. Median latency increased from 1.04 to 1.62 seconds. The host efficiency check flagged both time and token growth. The framework sweep produced identical selected SQL across all three runtimes at each width. Four workers used about four times the tokens while solving the same single distinct ticket. Eight synthetic tickets cannot establish production rankings.

The Monday refresh writes a discovery feed to the separate `research-data` branch. The site keeps a bundled snapshot if the feed is unavailable. Source metadata does not update reviewed claims or change their dates. Run `python3 scripts/refresh.py radar.json` with an authenticated GitHub CLI to refresh a local copy.

## 🧪 Version 2 · Independent experiments

[**Benchmark lab**](https://dmoliveira.github.io/agent-swarm-atlas/benchmark.html) · [Reproduce the experiments](bench/README.md) · [Raw evidence](docs/runs)

A sixteen-worker vote used 16× the tokens of one worker and matched its 3/18 pass count. Voting fixed two failures and introduced two others. The pilot includes 270 patch selections, 108 expression-writing trials and 36 additional Git replays. These small synthetic tests make coordination costs visible. They do not rank production frameworks.

| Question | Open the tool |
|---|---|
| Which techniques lost ground? | [Below-baseline comparisons](https://dmoliveira.github.io/agent-swarm-atlas/results.html#losses) |
| Which tool fits my workload? | [Compare two to five projects](https://dmoliveira.github.io/agent-swarm-atlas/compare.html) |
| What might another worker cost? | [Architecture and economics simulator](https://dmoliveira.github.io/agent-swarm-atlas/simulate.html) |
| Why did a run fail? | [Failure atlas](https://dmoliveira.github.io/agent-swarm-atlas/failures.html) |
| Which studies and examples are related? | [Research map](https://dmoliveira.github.io/agent-swarm-atlas/failures.html#map) · [40 follow-up studies](https://dmoliveira.github.io/agent-swarm-atlas/results.html#research) |

## 📊 [Results by technique](https://dmoliveira.github.io/agent-swarm-atlas/results.html)

Change the baseline within 11 published comparisons covering 42 method scores. The [full table](https://dmoliveira.github.io/agent-swarm-atlas/results.html#findings) also includes four observations and three foundational designs. Each row links to the source, limitations and a follow-up test.

Try [voting vs debate](https://dmoliveira.github.io/agent-swarm-atlas/results.html#study-1), [recursion depth](https://dmoliveira.github.io/agent-swarm-atlas/results.html#study-9) or [memory retrieval](https://dmoliveira.github.io/agent-swarm-atlas/results.html#study-12). Keep comparisons within one task and metric. The [CSV](docs/results.csv) contains selected published scores. Edit the source in `results.json` and rebuild the site to refresh the linked datasets.

## 📅 Chronological tables

[Software by first record](https://dmoliveira.github.io/agent-swarm-atlas/#software/table) · [Recent updates](https://dmoliveira.github.io/agent-swarm-atlas/#software/table/update-desc) · [Patterns](https://dmoliveira.github.io/agent-swarm-atlas/#patterns/table) · [Papers](https://dmoliveira.github.io/agent-swarm-atlas/#papers/table)

Cards and tables open newest first by the linked paper date or first software record. Choose **Newest update** for recent project activity. Use the 20-project shortlist or export the filtered rows to CSV.

[Field notes](https://dmoliveira.github.io/agent-swarm-atlas/notes.html) bring together library recommendations, results, practical tests, hosted options, migration guidance and methodology.

Compare claims, evidence and practical implications. Select a name for details or a date for the underlying source. Paper dates use the cited preprint month or publication year. Software dates represent the earliest selected public artifact. The 31 supplementary profiles use the oldest published GitHub release found in the repository, including previews, or the first source commit for GPTSwarm. Repositories can predate the features reviewed. The update column retains the original 2026 evidence window.

## 🧬 Second edition · from paper to experiment

[**18 architecture walkthroughs**](ARCHITECTURES.md) · [**31 additional repositories**](ADDITIONS.md) · [**Run the demos**](patterns.py)

Try `python3 patterns.py 6` to see how changing the cost of a bid changes the winning worker. Run `python3 patterns.py` to check every pattern without a model or API key.

| Decision | Compare | What to measure |
|---|---|---|
| How should agents disagree? | [Voting](ARCHITECTURES.md#pattern-1) vs [debate](ARCHITECTURES.md#pattern-2) | Corrections, regressions and extra calls |
| Where does work get coordinated? | [Blackboard](ARCHITECTURES.md#pattern-4) vs [environmental traces](ARCHITECTURES.md#pattern-5) | Duplicate work and stale facts |
| Who gets a task? | [Auction](ARCHITECTURES.md#pattern-6) vs [Contract Net](ARCHITECTURES.md#pattern-7) | Spend, completion and unclaimed jobs |
| What happens when a job stalls? | [Speculation](ARCHITECTURES.md#pattern-16) vs [recovery](ARCHITECTURES.md#pattern-17) | Wasted calls, latency and repeated side effects |

The original 140 profiles cover 139 repositories. The [supplement](additions.csv) brings coverage to **170 distinct repositories**, including adjacent infrastructure and training tools. The HTML explorer and original CSV/JSON retain the first edition. Use the [architecture CSV](architecture-map.csv) for paper, code, demo and evidence links.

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

The licenses in the catalog belong to the projects surveyed. Free code can still incur inference, hosting and subscription charges.

## Updating the site

With Python 3 and Pandoc installed, run `python3 build.py` from the repository root after editing the datasets. Preview with `python3 -m http.server --directory docs 8000` and open http://localhost:8000/. GitHub Pages serves the committed `docs/` folder on main. The bee illustration was generated with OpenAI image generation for this edition.
