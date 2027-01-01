[![Agent Swarm Atlas · 2027 field guide](docs/assets/cover.png)](https://dmoliveira.github.io/agent-swarm-atlas/)

**[Open the interactive atlas ↗](https://dmoliveira.github.io/agent-swarm-atlas/)** &nbsp; · &nbsp; [Software directory](https://dmoliveira.github.io/agent-swarm-atlas/#software) &nbsp; · &nbsp; [Research papers](https://dmoliveira.github.io/agent-swarm-atlas/#papers)

[![Release 4.15.0](https://img.shields.io/badge/release-v4.15.0-285782)](https://github.com/dmoliveira/agent-swarm-atlas/releases/tag/v4.15.0)
[![191 profiles](https://img.shields.io/badge/profiles-191-12695f)](https://dmoliveira.github.io/agent-swarm-atlas/#software)
[![84 library profiles](https://img.shields.io/badge/libraries-84-12695f)](https://dmoliveira.github.io/agent-swarm-atlas/#software/table/desc?form=Library)
[![Python 3.12](https://img.shields.io/badge/examples-Python_3.12-285782)](try_swarms.py)
[![1 January 2027](https://img.shields.io/badge/activity-1_Jan_2027-814823)](ACTIVITY.md)

# 🐝 Agent Swarm Atlas

**[What does a second test buy?](https://dmoliveira.github.io/agent-swarm-atlas/verification.html)** Replay four SQL selection rules with the same candidates. [Compare four studies](https://dmoliveira.github.io/agent-swarm-atlas/results.html?lab=verification&view=table#research) · [Download 96 settings](docs/experiments/verification.csv)

**[Can everyone agree and still fail?](https://dmoliveira.github.io/agent-swarm-atlas/selection.html#agreement)** Five of six unanimous two-worker sample passes failed a later SQL check in the Python replay. [Compare five 2026 debate studies](https://dmoliveira.github.io/agent-swarm-atlas/results.html?lab=selection&view=table#research).

**Who owns the answer, which tasks can overlap, and what happens when a worker fails?** Those three questions guide this survey of 191 profiles across 190 repositories.

[Browse the chronology](field-guide.md#2026-chronology) · [Read the playbook](TECHNIQUES.md) · [Compare results](field-guide.md#what-the-results-establish) · [Release notes](CHANGELOG.md)

## 🧭 Start here

[Read the report](REPORT.md) · [Open the illustrated version](https://dmoliveira.github.io/agent-swarm-atlas/report.html) · [Find the research](https://dmoliveira.github.io/agent-swarm-atlas/report.html#research) · [See tested tools](https://dmoliveira.github.io/agent-swarm-atlas/report.html#tools) · [Compare results](https://dmoliveira.github.io/agent-swarm-atlas/report.html#results) · [Apply the lessons](https://dmoliveira.github.io/agent-swarm-atlas/report.html#lessons)

Use **Search** or **Ctrl/⌘ + K** to find pages and 299 entries. Try “LangGraph”, “GraphMeta” or “consensus voting”. Filter by category or use the arrow keys and Enter. The fieldbook also works offline.

When you leave a chapter of the report, open **Menu → Resume report** on another main-site page to return to it. Your browser keeps the chapter identifier in the current tab when session storage is available.

### Follow a question across experiments

**Browse the [software directory](https://dmoliveira.github.io/agent-swarm-atlas/#software/table/desc?form=Library)** with **Jump to**. Use ← and → to read adjacent entries in the filtered list. Close the reader to return to the last entry, or copy the browser address to share it.

[Choose a reading path](https://dmoliveira.github.io/agent-swarm-atlas/handbook.html#paths) or start with a specific question.

| Question | Start here | Finish with |
|---|---|---|
| How do we choose an answer? | [Local pilot](https://dmoliveira.github.io/agent-swarm-atlas/benchmark.html) | [Adaptive routing](https://dmoliveira.github.io/agent-swarm-atlas/adaptive.html) |
| Did the work happen exactly once? | [Agent discovery](https://dmoliveira.github.io/agent-swarm-atlas/bridge.html) | [Worker crashes](https://dmoliveira.github.io/agent-swarm-atlas/crash.html) |
| Can a handoff hide a mistake? | [Silent swaps](https://dmoliveira.github.io/agent-swarm-atlas/handoffs.html) | [Repair decisions](https://dmoliveira.github.io/agent-swarm-atlas/remap.html) |
| Which jobs finish when resources run short? | [Communication paths](https://dmoliveira.github.io/agent-swarm-atlas/topology.html) | [Tool concurrency](https://dmoliveira.github.io/agent-swarm-atlas/capacity.html) |

In [Results](https://dmoliveira.github.io/agent-swarm-atlas/results.html#comparison), use **Copy link** to share the selected comparison and table filters. Use **View technique** to inspect the corresponding row.

## 📚 Complete research fieldbook · v4.9

[Read online](https://dmoliveira.github.io/agent-swarm-atlas/fieldbook.html) · [Download HTML](https://github.com/dmoliveira/agent-swarm-atlas/releases/download/v4.9.0/fieldbook.html) · [Download PDF](https://github.com/dmoliveira/agent-swarm-atlas/releases/download/v4.9.0/fieldbook.pdf)

- Read 17 experiment summaries, 73 research entries, 191 software profiles and 18 coordination techniques in one place.
- Follow five decisions from a practical question to the study, implementation option, technique and Atlas result. Tool profiles describe the catalog snapshot. The experiments identify the software actually tested.
- Search within and across sections, expand matching entries or print a selection. The standalone HTML includes the text, styling and search code. External links require a connection.

This edition consolidates previously reviewed evidence. It adds no new model measurements or live pricing checks.

## 📖 Research handbook · v4.8

[Search 17 experiments](https://dmoliveira.github.io/agent-swarm-atlas/handbook.html) · [Read the Markdown handbook](HANDBOOK.md) · [Download the evidence table](docs/handbook.csv)

Each entry documents the question, tools, results, lessons, limitations and next test. Follow the links to the lab, data, methods and offline checks. Use the evidence filter to distinguish [local model trials](https://dmoliveira.github.io/agent-swarm-atlas/handbook.html?kind=Model%20trial#studies) from controlled tests, simulations and replays.

## 🧩 Version 4.7 · Repairing silent swaps

[Try the repair lab](https://dmoliveira.github.io/agent-swarm-atlas/remap.html) · [Repeat the same example](https://dmoliveira.github.io/agent-swarm-atlas/remap.html?bits=0011&worker=all#results) · [Read the methods](https://github.com/dmoliveira/agent-swarm-atlas/blob/v4.7.0/bench/REMAP.md)

- Compare six decisions on the same 2,304 handoffs. Taking the first changed answer fixed 48 mistakes and introduced 48 more. Voting always preserved the original.
- Change the second binary example and inspect how many answers were correct, wrong or held for review. Four of 16 settings distinguish all sources.
- With distinct signatures, selecting from three candidates returned 672 correct answers and held 1,632. Rewiring recovered all 2,304 under the strict assumption of stable one-to-one copying.

This is a deterministic replay. No model ran. The release includes all 384 score rows, the original cases and a source archive.

## 🔎 Version 4.6 · Silent swaps

[Trace a handoff](https://dmoliveira.github.io/agent-swarm-atlas/handoffs.html) · [Compare six checks](https://dmoliveira.github.io/agent-swarm-atlas/handoffs.html#scores) · [Read the method](https://github.com/dmoliveira/agent-swarm-atlas/blob/v4.6.0/bench/HANDOFFS.md)

- Follow four fields across a handoff. Rotate rows or aliases, compare the two diagrams, and share a specific case.
- Across 2,304 deterministic SQLite cases, the two rewrites together flagged 1,104 of 1,680 wrong originals. They also flagged 48 correct originals. A disagreement alone cannot tell you which answer to keep.
- A trusted row with equal pairs missed 720 errors. Distinct values caught every wrong permutation in this exercise.

This is an independent illustration inspired by [GraphMeta](https://arxiv.org/abs/2612.51150). It tests pure copying under four fixed rules. No language model was evaluated. [Download the CSV](docs/handoffs.csv).

## 📊 Version 4.5 · Six coordination decisions

[Read the illustrated brief](https://dmoliveira.github.io/agent-swarm-atlas/brief.html) · [Compare the six studies](https://dmoliveira.github.io/agent-swarm-atlas/results.html?lab=brief&view=table#research) · [Search all 73](https://dmoliveira.github.io/agent-swarm-atlas/results.html#research)

- **Handoffs and planning.** GraphMeta flagged 51 of 152 later SQL failures, leaving 101 undetected. Compare shared agreement records and joint planning against protocol-only and pairwise alternatives.
- **Routing and serving.** Follow the recall, cost and latency trade-off when routing across 1,289 agents. Inspect how Cast savings vary by cluster size and how Cardea handles cache pressure.
- **Reusable evidence.** Each chart links to its source and gives a follow-up test. The study export now includes demo, dataset and interpretation fields when available.

These are author-reported results from six December 2026 preprints. The charts preserve each study’s units and distinguish workload ranges from confidence intervals. Atlas has not independently reproduced these experiments.

## 🗓️ Version 4.4 · Weekly changes

[See the latest intervals](https://dmoliveira.github.io/agent-swarm-atlas/changes.html) · [Only releases](https://dmoliveira.github.io/agent-swarm-atlas/changes.html?kind=release) · [First comparison](https://dmoliveira.github.io/agent-swarm-atlas/changes.html?period=2027-01-01T11%3A00%3A00Z) · [Collection method](ACTIVITY.md#weekly-history)

The Monday feed now preserves changes between checks. The first interval found 26 dated events across 23 repositories in 90 minutes. Use the filters to share a view or export the visible rows. Keep the installed version in mind when reading an upstream announcement.

| Release | What the maintainers reported | First check |
|---|---|---|
| [Swarm v0.2.0](https://github.com/swarm-agent/swarm/releases/tag/v0.2.0) | Rewrite following v0.1.59 | Verify configuration and data compatibility separately |
| [AgentOS v0.28.0](https://github.com/framerslab/agentos/releases/tag/v0.28.0) | Starting a workflow now runs eligible steps and can incur model calls | Count calls with a mock provider before upgrading |
| [Oh My OpenAgent v5.1.209](https://github.com/code-yeongyu/oh-my-openagent/releases/tag/v5.1.209) | Held messages resume in order, with a known risk to edits during memory cleanup | Verify the install channel and resume a numbered sequence |

## 🧵 Version 4.3 · Who finished the job?

[Replay a worker exit](https://dmoliveira.github.io/agent-swarm-atlas/crash.html) · [Filter results by worker count](https://dmoliveira.github.io/agent-swarm-atlas/crash.html#results) · [Compare four studies](https://dmoliveira.github.io/agent-swarm-atlas/results.html?lab=crash&view=table#research) · [Download scores](docs/crash/scores.csv)

In 400 trials, up to eight workers competed for the same ticket across two SQLite databases. **Checking before sending recorded success on all 80 tickets, yet 50 had duplicate writes.** The receiver must be able to recognize an operation even when the sender loses the receipt.

| Policy | Confirmed exactly once | No write | Duplicate tickets | Sends |
|---|---:|---:|---:|---:|
| [Check then send](https://dmoliveira.github.io/agent-swarm-atlas/crash.html?rule=check&width=8&cut=clean#replay) | 30 / 80 | 0 | 50 | 265 |
| [Claim once](https://dmoliveira.github.io/agent-swarm-atlas/crash.html?rule=claim&cut=before#replay) | 40 / 80 | 20 | 0 | 60 |
| [Pending](https://dmoliveira.github.io/agent-swarm-atlas/crash.html?rule=pending#replay) | 60 / 80 | 0 | 20 | 100 |
| [Receiver key](https://dmoliveira.github.io/agent-swarm-atlas/crash.html?rule=key#replay) | 80 / 80 | 0 | 0 | 265 |
| [Pending + key](https://dmoliveira.github.io/agent-swarm-atlas/crash.html?rule=both#replay) | 80 / 80 | 0 | 0 | 100 |

Claim once left another 20 tickets written but unconfirmed. Among the two keyed policies, recording pending work cut sends by 62.3% while total wall time increased from 31.03 to 31.84 seconds. These are controlled local schedules with a forced race. [Methods, timing limits and raw evidence](bench/CRASH.md).

## 🧾 Version 4.2 · Did the worker write twice?

[Replay a lost receipt](https://dmoliveira.github.io/agent-swarm-atlas/receipts.html) · [View all seven scenarios](https://dmoliveira.github.io/agent-swarm-atlas/receipts.html#compare) · [Compare four papers](https://dmoliveira.github.io/agent-swarm-atlas/results.html?lab=receipts&view=table#research) · [Download scores](docs/receipts/scores.csv)

A JavaScript client sends a ticket to a Python worker. The worker can finish before the reply disappears. In 42 blind-retry trials the client received **36 receipts**. Only **12** corresponded to a single write.

| Initial policy | Receipts | Exactly one write | Both |
|---|---:|---:|---:|
| [Resend](https://dmoliveira.github.io/agent-swarm-atlas/receipts.html?fault=after#replay) | 36 | 12 | 12 |
| [Look up first, no key](https://dmoliveira.github.io/agent-swarm-atlas/receipts.html?fault=pending&left=lookup#replay) | 42 | 30 | 30 |
| [Memory key](https://dmoliveira.github.io/agent-swarm-atlas/receipts.html?fault=reset&left=memory#replay) | 36 | 36 | 30 |
| [Key stored with the write](https://dmoliveira.github.io/agent-swarm-atlas/receipts.html?fault=twice#replay) | 36 | 42 | 36 |

In a [separate follow-up](https://dmoliveira.github.io/agent-swarm-atlas/receipts.html?stage=follow&fault=twice#replay), two policies paired a persistent key with a record lookup. Both confirmed 42 of 42. Checking after two missing replies saved 12 requests overall and required 18 additional sends. [Compare the costs](https://dmoliveira.github.io/agent-swarm-atlas/receipts.html#cost). These were deterministic local SQLite writes under seven schedules. [Methods and limitations](bench/RECEIPTS.md).

## 🗓️ Version 4.1 · Who shipped a change?

[See all 46 repositories with activity](https://dmoliveira.github.io/agent-swarm-atlas/#software/table/activity-desc?signal=any) · [Browse 20 additions](https://dmoliveira.github.io/agent-swarm-atlas/#software/table/desc?review=expansion) · [Download the full CSV](docs/catalog.csv) · [Check the sources](ACTIVITY.md)

From midnight through 09:30 UTC on 1 January, 17 repositories published regular releases, eight published previews and 44 had default-branch commits. Counts overlap. The [13 library profiles](https://dmoliveira.github.io/agent-swarm-atlas/#software/table/activity-desc?signal=any&form=Library) have individual change notes and suggested checks. [Compare the four libraries with regular releases](https://dmoliveira.github.io/agent-swarm-atlas/compare.html?pick=AgentOS&pick=Omega&pick=Rig&pick=Ax) or filter the directory by cost, license and access. A release in a shared repository may concern a different package.

### What happens when an agent moves?

[Replay the JavaScript → Python handoff](https://dmoliveira.github.io/agent-swarm-atlas/bridge.html) using the official A2A SDKs. One client reads the agent card before every fourth message. Another reads it again only after the test server rejects an obsolete address before the worker starts. With one address change per batch, the policies used the same number of requests and differed by 72 deliveries.

| Policy | Received | Card reads | Send attempts | Total HTTP requests |
|---|---:|---:|---:|---:|
| [Every four](https://dmoliveira.github.io/agent-swarm-atlas/bridge.html?rule=four&move=5&ticket=6#replay) | 456 / 528 | 132 | 528 | 660 |
| [Refresh on rejection](https://dmoliveira.github.io/agent-swarm-atlas/bridge.html?rule=retry&move=5&ticket=6#replay) | 528 / 528 | 88 | 572 | 660 |
| [Always discover](https://dmoliveira.github.io/agent-swarm-atlas/bridge.html?rule=always&move=5#replay) | 528 / 528 | 528 | 528 | 1,056 |
| [Reuse](https://dmoliveira.github.io/agent-swarm-atlas/bridge.html?rule=reuse&move=5#replay) | 264 / 528 | 44 | 528 | 572 |

Refresh required 44 additional send attempts. The test used local deterministic receipts, with no model calls. A timeout after an operation can leave its outcome unknown. [Read the protocol and limits](bench/BRIDGE.md) · [Compare four related papers](https://dmoliveira.github.io/agent-swarm-atlas/results.html?lab=bridge&view=table#research) · [Inspect the recorded events](docs/bridge/requests.json)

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

[Compare all 36 settings](https://dmoliveira.github.io/agent-swarm-atlas/capacity.html#sweep) · [Read the study](bench/CAPACITY.md) · [Search 73 follow-up studies](https://dmoliveira.github.io/agent-swarm-atlas/results.html?view=table#research) · [Download the data](https://github.com/dmoliveira/agent-swarm-atlas/releases/tag/v4.0.0)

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

[Software by first record](https://dmoliveira.github.io/agent-swarm-atlas/#software/table) · [2027 activity](https://dmoliveira.github.io/agent-swarm-atlas/#software/table/activity-desc?signal=any) · [2026 updates](https://dmoliveira.github.io/agent-swarm-atlas/#software/table/update-desc) · [Patterns](https://dmoliveira.github.io/agent-swarm-atlas/#patterns/table) · [Papers](https://dmoliveira.github.io/agent-swarm-atlas/#papers/table)

Cards and tables open newest first by the linked paper date or first software record. Choose **2027 activity** for repository events or **Newest 2026 update** for the reviewed version. Use the 20-project shortlist or export the filtered rows to CSV.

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

The original 140 profiles cover 139 repositories. The [supplement](additions.csv) expanded coverage to 170 distinct repositories. The [January review](ACTIVITY.md) adds 20 and enriches the previous 31. Find the combined [CSV](docs/catalog.csv) and [Pages data](docs/index.json) here. The HTML explorer and original CSV/JSON retain the first edition. Use the [architecture CSV](architecture-map.csv) for paper, code, demo and evidence links.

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

- **[Original field guide](field-guide.md)** covers authors, companies, license terms, costs, claims, results, follow-up work and usage. Start with the [migration notes](field-guide.md#migrations-and-exclusions) before adopting an older project.
- **[First-edition CSV](swarm-catalog.csv) · [JSON](swarm-catalog.json)** contain 45 fields per profile. Use `id` as the key within this snapshot. Two profiles share a repository.
- **[Search record](search-method.md)** documents 21 searches and 819 distinct candidate repositories. Coverage includes projects discovered separately. A dated update establishes activity at that point. Check current maintenance and terms before adoption.

## 🧪 Run three coordination checks

With [uv](https://docs.astral.sh/uv/) installed, run this from the repository root.

```sh
uv run --python 3.12 try_swarms.py
```

The first run downloads dependencies. Scripted replies drive the actual SDKs without API keys or model charges. The checks exercise a Strands handoff, an OpenAI ownership transfer and two LangGraph workers that must overlap before joining. They measure control flow only.

## 📚 How to read the snapshot

The original 140 profiles include 37 repositories created in 2026. Eight of those are libraries or SDKs. Four additional package names appeared in older repositories. The remaining 99 profiles cover earlier projects with 2026 updates. A first distribution record can postdate the original launch.

The licenses in the catalog belong to the projects surveyed. Free code can still incur inference, hosting and subscription charges.

## Updating the site

With Python 3 and Pandoc installed, run `python3 build.py` from the repository root after editing the datasets. Preview with `python3 -m http.server --directory docs 8000` and open http://localhost:8000/. GitHub Pages serves the committed `docs/` folder on main. The bee illustration was generated with OpenAI image generation for this edition.
