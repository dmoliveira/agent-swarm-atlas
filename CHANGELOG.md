# v4.15.0 · What does a second test buy?

[Replay the votes](https://dmoliveira.github.io/agent-swarm-atlas/verification.html) · [Compare the papers](https://dmoliveira.github.io/agent-swarm-atlas/results.html?lab=verification&view=table#research) · [Download the counts](https://dmoliveira.github.io/agent-swarm-atlas/experiments/verification.csv)

- Compare four rules on saved SQL answers. Switch worker count, runtime and the input used for verification. Inspect the queries behind a rescue and a loss.
- With two workers, a known sample answer raised passes from one to two in 24 Python attempts. Adding a second key gave no further gain. With four workers, voting on the sample and refunds lost one of two passes.
- Execution counts assume all candidates are tested. Scoring uses the four remaining inputs, including a post-hoc check. The same eight tasks and seeds recur across settings.
- Four new studies bring the research collection to 73 papers and the offline fieldbook to 299 entries.

# v4.14.0 · When unanimous votes fail

[Inspect the replay](https://dmoliveira.github.io/agent-swarm-atlas/selection.html#agreement) · [Compare five studies](https://dmoliveira.github.io/agent-swarm-atlas/results.html?lab=selection&view=table#research) · [Download the counts](https://dmoliveira.github.io/agent-swarm-atlas/experiments/agreement.csv)

- In 24 Python attempts with two workers, 15 pairs produced identical valid output. Nine already missed the sample. Five of the remaining six selected queries failed later checks.
- With four workers, six teams agreed, three passed the sample and one passed every check. These small groups come from eight repeated tasks. The replay uses saved answers without peer discussion or new inference.
- Compare five 2026 studies on agent selection, confidence, minority answers, persuasion and selective debate. Each entry links to a paper and separates the reported result from its limits and a suggested test.
- The Results page now covers 69 studies. Search and the offline fieldbook cover 295 entries.

# v4.13.0 · Browse the directory without losing your place

[Software libraries](https://dmoliveira.github.io/agent-swarm-atlas/#software/table/desc?form=Library) · [Patterns](https://dmoliveira.github.io/agent-swarm-atlas/#patterns) · [Papers](https://dmoliveira.github.io/agent-swarm-atlas/#papers/table)

- Use **Jump to** to open any entry in the filtered list. **Filters** brings search and sorting back into view.
- Move through entries with the arrow buttons or the left and right arrow keys. The counter follows the current filters and sort order.
- Jump to a section within an entry, such as evidence, installation or source links. Close the reader to return to the last entry you viewed.
- Share the address of an open pattern, paper or software profile. It retains the current view, search and filters.

The research data and scores are unchanged.

# v4.12.0 · Reading paths and shareable comparisons

[Choose a reading path](https://dmoliveira.github.io/agent-swarm-atlas/handbook.html#paths) · [Compare methods](https://dmoliveira.github.io/agent-swarm-atlas/results.html#comparison) · [Open an example](https://dmoliveira.github.io/agent-swarm-atlas/results.html?outcome=Reasoning&evidence=Comparison&sort=asc#study-1/4/0)

- Follow 17 experiments in four paths. Each lab shows its place in the sequence, a chapter selector, study notes and links to the previous and next steps.
- Jump between the comparison chart, losses, technique table and papers. The active section stays highlighted while reading.
- Use **Copy link** to keep the chosen baseline and candidate with the table filters and sort order. Use **View technique** to return to the chart’s table row. Opening a comparison from a row adds a browser history entry, so Back returns to the filtered table.
- Existing comparison URLs still work. This release changes navigation and leaves the underlying scores unchanged.

# v4.11.0 · Search and resume reading

[Open the report](https://dmoliveira.github.io/agent-swarm-atlas/report.html) · [Browse the Atlas](https://dmoliveira.github.io/agent-swarm-atlas/) · [Download the search index](https://dmoliveira.github.io/agent-swarm-atlas/search.json)

- Use the magnifying glass or Ctrl/⌘ + K to search page names and 290 entries. Filter by tools, research, techniques or experiments. Arrow keys move between matches and Enter opens the selected one.
- Open a software profile, research summary, technique result or experiment directly. Try “LangGraph”, “GraphMeta” or “consensus voting”.
- The report highlights the current chapter and shows reading progress. On phones, chapter links stay above the text as you scroll. On another main-site page, open Menu and choose **Resume report** to return to the last chapter in this tab.

The resume link uses tab-scoped browser storage when available. It remembers only a chapter identifier. The standalone fieldbook retains its own offline search.

# v4.10.0 · A reading guide and a searchable menu

[Read the report](https://dmoliveira.github.io/agent-swarm-atlas/report.html) · [Browse the Atlas](https://dmoliveira.github.io/agent-swarm-atlas/) · [See practical lessons](https://dmoliveira.github.io/agent-swarm-atlas/handbook.html#lessons)

- Start with the report, software directory, study comparisons or experiment lessons from the homepage.
- Use **Menu** or **Ctrl/⌘ + K** on the main site to find a page or lab. Enter follows the first result. Escape closes the menu. The offline fieldbook has its own chapter links and full-text search.
- Read four chapters on research, tested tools, results and lessons. Trace the paired wins and losses behind equal pass counts, inspect the cost of extra workers and follow the data links.
- Long lists of lab shortcuts now fold away above the catalog and technique comparison. The directory, sort order and existing deep links are preserved.

This release explains existing findings. It adds no new benchmark measurements.

# v4.9.0 · Offline research fieldbook

[Read online](https://dmoliveira.github.io/agent-swarm-atlas/fieldbook.html) · [Download HTML](https://github.com/dmoliveira/agent-swarm-atlas/releases/download/v4.9.0/fieldbook.html) · [Download PDF](https://github.com/dmoliveira/agent-swarm-atlas/releases/download/v4.9.0/fieldbook.pdf)

- Read 17 experiment summaries, 64 research entries, 191 software profiles and 18 coordination techniques in one place.
- Follow five decisions from a practical question to the study, implementation option, technique and Atlas result. Tool profiles describe the catalog snapshot. The experiments identify the software actually tested.
- Search within and across sections, expand matching entries or print a selection. The standalone HTML includes the text, styling and search code. External links require a connection.

This edition consolidates previously reviewed evidence. It adds no new model measurements or live pricing checks.

# v4.8.0 · Research handbook

[Open the handbook](https://dmoliveira.github.io/agent-swarm-atlas/handbook.html) · [Read on GitHub](https://github.com/dmoliveira/agent-swarm-atlas/blob/v4.8.0/HANDBOOK.md) · [Download the table](https://dmoliveira.github.io/agent-swarm-atlas/handbook.csv)

- Follow 17 experiments from question and tools to measured result, practical lesson, limitation and next test. Each entry links to the lab, scores, methods and verification script.
- Search by tool or decision and share a filtered view. Four evidence types distinguish model trials, controlled software tests, saved-case replays and simulations.
- Explore 64 follow-up studies, 191 software profiles and 18 coordination patterns through the linked directories.
- The repository handbook, site and CSV are generated from the same reviewed notes. Both workflows check that the three outputs match.

This release documents existing evidence. It adds no new model runs. Cases recur across studies, so their totals overlap.

# v4.7.0 · Repairing silent swaps

[Try the repair lab](https://dmoliveira.github.io/agent-swarm-atlas/remap.html) · [Repeat the same example](https://dmoliveira.github.io/agent-swarm-atlas/remap.html?bits=0011&worker=all#results) · [Read the methods](https://github.com/dmoliveira/agent-swarm-atlas/blob/v4.7.0/bench/REMAP.md)

- Compare six decisions on the same 2,304 handoffs. Taking the first changed answer fixed 48 mistakes and introduced 48 more. Voting always preserved the original.
- Change the second binary example and inspect how many answers were correct, wrong or held for review. Four of 16 settings distinguish all sources.
- With distinct signatures, selecting from three candidates returned 672 correct answers and held 1,632. Rewiring recovered all 2,304 under the strict assumption of stable one-to-one copying.

This is a deterministic replay. No model ran. The release includes all 384 score rows, the original cases and a source archive.

# v4.6.0 · Silent swaps

[Trace a handoff](https://dmoliveira.github.io/agent-swarm-atlas/handoffs.html) · [Compare six checks](https://dmoliveira.github.io/agent-swarm-atlas/handoffs.html#scores) · [Read the method](https://github.com/dmoliveira/agent-swarm-atlas/blob/v4.6.0/bench/HANDOFFS.md)

- Follow four fields across a handoff. Rotate rows or aliases, compare the two diagrams, and share a specific case.
- Across 2,304 deterministic SQLite cases, the two rewrites together flagged 1,104 of 1,680 wrong originals. They also flagged 48 correct originals. A disagreement alone cannot tell you which answer to keep.
- A trusted row with equal pairs missed 720 errors. Distinct values caught every wrong permutation in this exercise.

This is an independent illustration inspired by [GraphMeta](https://arxiv.org/abs/2612.51150). It tests pure copying under four fixed rules. No language model was evaluated. The CSV and source archive are attached.

# v4.5.0 · Six coordination decisions

[Read the illustrated brief](https://dmoliveira.github.io/agent-swarm-atlas/brief.html) · [Compare the six studies](https://dmoliveira.github.io/agent-swarm-atlas/results.html?lab=brief&view=table#research) · [Search all 64](https://dmoliveira.github.io/agent-swarm-atlas/results.html#research)

- **Handoffs and planning.** GraphMeta flagged 51 of 152 later SQL failures, leaving 101 undetected. Compare shared agreement records and joint planning against protocol-only and pairwise alternatives.
- **Routing and serving.** Follow the recall, cost and latency trade-off when routing across 1,289 agents. Inspect how Cast savings vary by cluster size and how Cardea handles cache pressure.
- **Reusable evidence.** Each chart links to its source and gives a follow-up test. The study export now includes demo, dataset and interpretation fields when available.

These are author-reported results from six December 2026 preprints. The charts preserve each study’s units and distinguish workload ranges from confidence intervals. Atlas has not independently reproduced these experiments.

# v4.4.0 · Weekly changes and release reviews

[Explore the timeline](https://dmoliveira.github.io/agent-swarm-atlas/changes.html) · [Filter releases](https://dmoliveira.github.io/agent-swarm-atlas/changes.html?kind=release) · [Read the three reviews](https://dmoliveira.github.io/agent-swarm-atlas/changes.html#review)

- The existing Monday research radar now appends a dated interval to the public feed. Pages shows the newest events first and keeps a bundled history for offline use after the static files load.
- Compare commits, releases and previews with the catalog version. Filter by category or search text, share the selected interval and export the visible rows to CSV.
- The first comparison covers 09:30–11:00 UTC on January 1. It found 22 commits, three regular releases and one preview across 23 repositories. The cumulative count since midnight rose from 46 to 47 of 190 repositories.
- Review the Swarm rewrite, AgentOS workflow execution changes and Oh My OpenAgent delivery fix. The notes identify migration risks and propose checks for adopters.

Each interval samples at most one event per type per repository. Weekly observations are automated. Maintainer claims and suggested checks remain distinct from Atlas experiments. The two frozen snapshots, the initial comparison and a source archive are attached.

# v4.3.0 · Worker crashes and competing deliveries

[Replay the handoff](https://dmoliveira.github.io/agent-swarm-atlas/crash.html) · [Filter the results](https://dmoliveira.github.io/agent-swarm-atlas/crash.html#results) · [Read the study](https://github.com/dmoliveira/agent-swarm-atlas/blob/v4.3.0/bench/CRASH.md)

- **400 local trials.** One, two, four or eight threads read the same ticket. We captured 100 controls and 300 abrupt child process exits across five recovery policies.
- **What the sender missed.** Check then send recorded completion on all 80 tickets. The receiver held duplicate writes for 50 of them. Claim once prevented duplicates but left 20 tickets unwritten.
- **Two ways to confirm one write.** Both receiver-key strategies confirmed all 80 tickets. Adding a pending record reduced delivery attempts from 265 to 100, with slightly higher total elapsed time on this machine.
- **58 follow-up studies.** [Four additional papers](https://dmoliveira.github.io/agent-swarm-atlas/results.html?lab=crash&view=table#research) connect execution evidence, checkpoint recovery, memory repair and serverless transactions. [Implementation checks](https://dmoliveira.github.io/agent-swarm-atlas/crash.html#apply) cover the AWS outbox pattern, Inngest and Temporal.
- Both GitHub workflows now use the pinned Node 24 version of [actions/checkout v7.0.1](https://github.com/actions/checkout/releases/tag/v7.0.1) and audit the new capture.

These forced schedules use two SQLite stores on one host. No model or remote service was benchmarked. Downloads include the event capture, 125 score rows, paired diagnostics, study index and source archive.

# v4.2.0 · Lost receipts and duplicate work

[Replay a missing reply](https://dmoliveira.github.io/agent-swarm-atlas/receipts.html) · [Compare recovery policies](https://dmoliveira.github.io/agent-swarm-atlas/receipts.html#compare) · [Read the methods](https://github.com/dmoliveira/agent-swarm-atlas/blob/v4.2.0/bench/RECEIPTS.md)

- **252 initial trials.** A JavaScript A2A client submitted work to a Python worker. Blind retries returned 36 receipts for 42 tickets. Only 12 of those tickets had exactly one write. Adding a key only on retry produced the same 30 duplicate writes as a blind retry.
- **126 follow-up trials.** A key stored with the effect prevented duplicate writes across the seven schedules. Reading the record before retry and after two missing replies both confirmed 42 of 42 tickets. Checking last used 84 requests versus 96, at the cost of 18 more send attempts.
- **Interactive comparison.** Choose a failure, compare two event traces and score them by receipt, committed writes or both. [Change the cost of a send](https://dmoliveira.github.io/agent-swarm-atlas/receipts.html#cost) to see when lookup order matters.
- **54 follow-up studies.** [Four new papers](https://dmoliveira.github.io/agent-swarm-atlas/results.html?lab=receipts&view=table#research) connect recovery research to these cases. [Implementation notes](https://dmoliveira.github.io/agent-swarm-atlas/receipts.html#tools) cover Temporal, Restate and Trigger.dev.

The local worker used a single SQLite row per effect. The supplementary lookup stayed available. The fixed schedules illustrate failure modes and do not estimate production reliability. The downloads include both captures, the score table, matched diagnostics, research index and source archive.

# v4.1.0 · Repository activity and cross-language handoffs

[See 2027 updates](https://dmoliveira.github.io/agent-swarm-atlas/#software/table/activity-desc?signal=any) · [Compare 13 libraries](https://dmoliveira.github.io/agent-swarm-atlas/#software/table/activity-desc?signal=any&form=Library) · [Replay ticket 6](https://dmoliveira.github.io/agent-swarm-atlas/bridge.html?move=5&ticket=6&rule=retry#replay)

- **191 profiles across 190 repositories.** Twenty additions include five more A2A SDKs, the CLI, LangGraph4j, AgentOS, Qwen Code and OpenMAIC. All 31 supplemental profiles gained steward, license source, access and service cost information.
- **46 repositories with 2027 activity.** From midnight through 09:30 UTC on January 1, we found 17 with regular releases, eight with previews and 44 with commits. These counts overlap. The [source timeline](https://github.com/dmoliveira/agent-swarm-atlas/blob/v4.1.0/ACTIVITY.md) separates 2027 events from reviewed 2026 versions. A quiet first morning says little about maintenance.
- **New filters, share links and exports.** Filter by event type, category, license, code access, cost and edition. Read the actual change and a suggested check for each of the 13 library profiles. Two new [comparison presets](https://dmoliveira.github.io/agent-swarm-atlas/compare.html) cover A2A clients and parallel coding. Opening a profile now leaves the homepage cards intact.
- **2,304 local A2A trials.** A JavaScript client sent messages to a Python server. After an endpoint move, periodic discovery and refresh on rejection each cost 660 HTTP requests. They delivered 456 and 528 of 528 messages respectively. Refresh used 44 extra send attempts. Only the test server’s explicit rejection before work began made this retry safe. See [methods and limitations](https://github.com/dmoliveira/agent-swarm-atlas/blob/v4.1.0/bench/BRIDGE.md).
- **50 follow-up studies.** Four [new protocol studies](https://dmoliveira.github.io/agent-swarm-atlas/results.html?lab=bridge&view=table#research) connect published claims with practical checks and code where available.

Downloads include the full catalog, dated repository evidence, research index, individual ticket records, CSV and JSON results, matched efficiency diagnostics and a source archive.

# v4.0.0 · Architecture guide and tool concurrency

[Choose a starting architecture](https://dmoliveira.github.io/agent-swarm-atlas/guide.html) for six common jobs. Each of eleven designs includes an editable handoff diagram, a three-library comparison, the supporting evidence and a test to try. Download a plan or share the selected constraints.

[Compare seven schedules](https://dmoliveira.github.io/agent-swarm-atlas/capacity.html#sweep) across 36 combinations of tool limits, restart costs and delay order. Rank by deadlines met, P95 completion time or setup turns. Inspect matched gains and losses, then select any of the 24 assignments to see its waits.

- **Two slots, one turn to resume.** Protected met 535 of 864 deadlines. Adaptive met 497, gaining 20 and losing 58. Its P95 flow was three rounds shorter.
- **Same launch priority.** Adaptive met seven more deadlines than Guarded launch at the cost of 12 extra turns. [One interruption](https://dmoliveira.github.io/agent-swarm-atlas/capacity.html#case) accounted for five of the seven gains. The paired interval included zero.
- **One slot instead of two.** Protecting three turns at a time led with 386 deadlines versus 378 under full protection. This cost 291 setup turns.
- **Six additional papers.** [Search 46 studies](https://dmoliveira.github.io/agent-swarm-atlas/results.html?view=table#research) by technique or lab, with links to author results and follow-up questions.

The [study](https://github.com/dmoliveira/agent-swarm-atlas/blob/v4.0.0/bench/CAPACITY.md) uses sampled durations from [SyFI TraceLab v0.0.2](https://github.com/uw-syfi/TraceLab/releases/tag/v0.0.2), Kan Zhu et al., [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Durations were rounded, capped and assigned to synthetic workflows. The simulations do not rank library performance. Architecture and software choices are editorial.

Downloads include the full offline replay source, guide routes, duration blocks, input assignments, 252 summary rows, paired statistics, all 6,048 schedules and the matched efficiency checks. Run `python3.12 tests/check_capacity.py` from the extracted repository root to verify the results.

# v3.9.0 · Parallel workflows and the cost of interruption

[Open the Workflow lab](https://dmoliveira.github.io/agent-swarm-atlas/workflows.html) to follow an analysis and a tool call through their final join. Select a restart cost, switch between five delay profiles or jump directly to a missed deadline. The [searchable research table](https://dmoliveira.github.io/agent-swarm-atlas/results.html?view=table#research) now covers 40 studies.

- Counting unfinished calls in the wait estimate met 630 of 864 deadlines versus 635 for completed calls alone. On identical launches, signed bias improved but average absolute error grew from 5.46 to 5.96 rounds. [Inspect the forecasts](https://dmoliveira.github.io/agent-swarm-atlas/workflows.html?policy=live&reference=done#forecast).
- Keeping analyses running saved 1,179 setup turns and gained 138 deadlines net at a one-turn restart cost. [Two workflows lost a deadline](https://dmoliveira.github.io/agent-swarm-atlas/workflows.html?batch=17&job=29&round=55#trace). With free restarts the net effect reversed to eight fewer deadlines.
- Spreading the same 5,031 waiting rounds evenly raised timely completions under protection from 768 to 840. [Compare all 15 conditions](https://dmoliveira.github.io/agent-swarm-atlas/workflows.html#matrix).

The [report](https://github.com/dmoliveira/agent-swarm-atlas/blob/v3.9.0/bench/WORKFLOWS.md) covers 2,880 schedules and 103,680 workflow completions. Aggregate timing counts were adapted from [SyFI TraceLab v0.0.2](https://github.com/uw-syfi/TraceLab/releases/tag/v0.0.2) by Kan Zhu et al. under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Workflow structure, deadlines, restart costs and worker slots are simulated.

# v3.8.0 · Forecast errors and the value of late work

[Open the Value lab](https://dmoliveira.github.io/agent-swarm-atlas/value.html) to compare eight scheduling rules, change what a late answer is worth and see which jobs gain or lose. [Browse 35 studies](https://dmoliveira.github.io/agent-swarm-atlas/results.html?view=table#research) by date, author, technique or lab. Share a filtered table or download its rows as CSV.

- During a burst with low forecasts and reduced capacity, correcting estimates met 19 more high-value deadlines and 27 fewer standard deadlines on balance. It earned 30.58 more points at the study’s 4× weight and 7.17 fewer at equal weights. With credit fading over 12 rounds, the comparison reverses near 1.57×.
- The correction earned more points in four settings, tied in four and earned fewer in four. [Inspect all twelve settings](https://dmoliveira.github.io/agent-swarm-atlas/value.html#matrix).
- [Reserving two slots](https://dmoliveira.github.io/agent-swarm-atlas/value.html?policy=reserve&reference=correct#compare) cleared older jobs 1.5 rounds sooner at the median in the main test. The final group lost 43 deadlines.
- [Five new papers](https://dmoliveira.github.io/agent-swarm-atlas/results.html?lab=value&view=table#research) connect published claims to proposed experiments. All 35 entries include author attribution and chronological dates.

The [study report](https://github.com/dmoliveira/agent-swarm-atlas/blob/v3.8.0/bench/VALUE.md) covers 1,920 schedules and 241,920 simulated completions. The same 20 assignments recur across conditions. Repricing changes the score of each recorded schedule. Points and rounds are illustrative units, with no live inference, network or revenue measurements.

# v3.7.0 · Adaptive scheduling and long waits

[Open the Dispatch lab](https://dmoliveira.github.io/agent-swarm-atlas/dispatch.html) to compare ten rules across ten arrival and capacity settings. [Search 30 studies](https://dmoliveira.github.io/agent-swarm-atlas/results.html#research) by text, technique or lab. Filters and individual handoffs have shareable links.

- Prioritizing reachable deadlines in deadline order beat automatic switching in all ten settings. When a burst coincided with a capacity drop, the fixed rule met 1,272 of 1,512 deadlines. Automatic switching met 1,222. Three tickets gained and 53 lost under switching.
- Promoting long-waiting tickets after 12 rounds cut the worst pause from 70 to 37 rounds but lost 35 routine deadlines compared with automatic switching. [Follow one ticket](https://dmoliveira.github.io/agent-swarm-atlas/dispatch.html?batch=2&ticket=GD&round=56#trace) whose first hop came 47 rounds earlier and whose receipt arrived just two rounds earlier.
- A 24-round trigger kept the same 1,222 tickets on time and cut the worst pause to 43 rounds. Total lateness increased by 2,161 rounds. All three variants used the same 6,048 hops in the main comparison.

The [report and replay instructions](https://github.com/dmoliveira/agent-swarm-atlas/blob/v3.7.0/bench/DISPATCH.md) cover 1,200 simulated schedules and 151,200 ticket completions. The same twelve assignments recur across settings. These tests measure simulated rounds and bytes. They cannot establish real network latency or guarantee that every ticket progresses under continuous load.

# v3.6.0 · Shared capacity and backpressure

[Open the queue lab](https://dmoliveira.github.io/agent-swarm-atlas/queues.html) to compare eight scheduling policies, three admission limits and nine combinations of load and capacity. Trace every handoff or jump to a ticket that gained or lost. The [research map](https://dmoliveira.github.io/agent-swarm-atlas/results.html#research) now covers 25 follow-up studies.

- With 48 bytes per round and arrivals every two rounds, earliest-deadline scheduling met 495 of 504 deadlines with a one-round queue, versus 283 with eager admission. P95 slowdown rose from 7× to 9× relative to solo service.
- Against eager FIFO, 220 tickets gained and two lost. The paired evaluator flags those two regressions. [Follow one missed deadline](https://dmoliveira.github.io/agent-swarm-atlas/queues.html?batch=2&ticket=AD#inspect).
- At 24 bytes, the one-round deadline policy met just 86 deadlines. Shortest remaining work with a two-round queue met 256.
- Limiting FIFO moved 7,458 waiting rounds upstream and left the same 277 tickets on time at the main setting.

The [simulation report](https://github.com/dmoliveira/agent-swarm-atlas/blob/v3.6.0/bench/QUEUES.md) covers 2,592 schedules and 108,864 ticket completions. All policies use identical routes and payloads. The study measures simulated rounds and bytes, with no live inference or network latency measurements.

# v3.5.0 · Rerouting and message budgets

[Try the interactive retry lab](https://dmoliveira.github.io/agent-swarm-atlas/recovery.html). Trace an update and its acknowledgement over two routes. Change the byte cap, outage, deadline or message format, then inspect the reader’s allocation. The [research map](https://dmoliveira.github.io/agent-swarm-atlas/results.html#research) now includes 20 follow-up studies.

- With a 128-byte cap, ten rounds and one worker offline, immediate duplication and timeout both delivered 210 full updates. Immediate duplication returned 210 receipts versus 168 for timeout.
- At fourteen rounds both returned all 210 receipts. Timeout used 9,492 bytes against 14,700 for immediate duplication.
- A 12-byte tuple preserved the five fields of a 67-byte JSON record. Omitting the reserved quantity saved two more bytes and produced 210 wrong allocations in 630 tests with immediate duplication.

The [study](https://github.com/dmoliveira/agent-swarm-atlas/blob/v3.5.0/bench/RECOVERY.md) covers 17,640 simulated transport runs and 540 comparison rows. It uses a scripted reader and fixed delays. Bytes count application payloads. Real latency, inference and billing were outside this experiment.

# v3.4.0 · Communication and shared memory

[Open the communication lab](https://dmoliveira.github.io/agent-swarm-atlas/topology.html) to compare ten policies, replay an outage and test whether the reader keeps the current revision. The [research map](https://dmoliveira.github.io/agent-swarm-atlas/results.html#research) now covers 16 follow-up studies with explicit links to relevant techniques.

- In 210 cases with a worker offline, both ring policies delivered 168 updates by round three. At five rounds flooding delivered all 210 with 798 transmissions. The fixed path still delivered 168 with 364 transmissions.
- Scoped board notifications reduced transmissions from 1,470 to 420 at the primary deadline. Taking the service offline blocked all 42 handoffs in the separate outage test.
- A delayed cache write after round two overwrote 126 of the ring’s 168 timely deliveries under arrival order. A version guard preserved those updates.

These are exhaustive results for [fixed simulation rules](https://github.com/dmoliveira/agent-swarm-atlas/blob/v3.4.0/bench/TOPOLOGY.md). All 2,604 paths, six deadlines and both memory rules can be replayed locally. No language models or live networks were benchmarked.

# v3.3.0 · Adaptive routing

Explore [adaptive routing](https://dmoliveira.github.io/agent-swarm-atlas/adaptive.html) across nine policies, three acceptance rules and four method orders. Inspect the SQL behind each call and compare a selected answer with the workers that would have been skipped.

- Locking a decided vote reduced calls from 96 to 85 with the same 24 selections. Ten of the 11 early winners failed.
- Solo 3B passed the same three attempts as strict escalation, using 24 calls instead of 47.
- A fourth check raised hybrid passes from 2 to 4 in the original order. Both gains came from [one known duplicate-day error](https://dmoliveira.github.io/agent-swarm-atlas/adaptive.html?gate=plus&policy=hybrid&trial=repeat+sales-0#decision). Verification queries rose from 390 to 532.

The [protocol](https://github.com/dmoliveira/agent-swarm-atlas/tree/02eca81/bench) was frozen before scoring. The [report](https://github.com/dmoliveira/agent-swarm-atlas/blob/v3.3.0/bench/ROUTING.md) covers 46 configurations and 1,104 decisions. All reuse 216 archived replies across eight synthetic SQL tickets. The 24 final databases are new. Call and token savings assume sequential replay. No new model inference, latency measurement or billing took place.

# v3.2.1 · SQLite replay compatibility

The [vote comparison](https://dmoliveira.github.io/agent-swarm-atlas/diversity.html?team=both&task=joint+winners&attempt=3#decision) documents a single rejected candidate with version-dependent SQL behavior. The replay checks independently probe column resolution and compare the exact expected diagnostics. All worker selections, aggregate scores and original data remain unchanged.

# v3.2.0 · Diversity and verification

Compare [96 fresh four-worker batches](https://dmoliveira.github.io/agent-swarm-atlas/diversity.html) on eight SQL tickets. The [frozen protocol](https://github.com/dmoliveira/agent-swarm-atlas/blob/ba36da3/bench/DIVERSITY.md) separated three verification databases from twelve final checks. Inspect every reply, its first failing input and the expected rows.

- Plain voting passed 2/24. Role labels alone passed 1/24. Different methods produced passing candidates on three attempts, with zero passes by vote and one after verification.
- The mixed replay matched the 3B solo reply at 3/24 with roughly four times the tokens. The same ticket accounted for all three passes.
- The study uses 384 fresh replies and archived 3B responses. Replays share candidates. Generation times varied during the run. These small synthetic tests do not establish production rankings.

[Reproduction guide and findings](https://github.com/dmoliveira/agent-swarm-atlas/blob/v3.2.0/bench/DIVERSITY.md) · [Paired comparison](https://dmoliveira.github.io/agent-swarm-atlas/diversity/summary.csv)

# v3.1.0 · Vote audit and corrected SQL scoring

[Replay each vote](https://dmoliveira.github.io/agent-swarm-atlas/selection.html) and compare [model scores](https://dmoliveira.github.io/agent-swarm-atlas/repairs.html) under the original five checks and the six-check audit.

- Graded all 552 saved replies, including discarded candidates. No new inference was performed.
- An out-of-order receipt caught two false passes. The 3B score changes from 5/24 to 3/24. The 1.5B result remains 1/24.
- In each runtime, four workers selected every available pass. On 22/24 trials none of their replies passed.
- Preserved original evidence. The additional case was designed after inspection. The dashboard, local preview and replay tests use the audited data by default.

# v3.0.1 · Fresh feed on first deployment

The [research radar](https://dmoliveira.github.io/agent-swarm-atlas/radar.html) now fetches the explicit branch reference to avoid the cached missing response observed when the feed was first created. The browser suite can verify delivery with ATLAS_CHECK_FEED=1. The bundled snapshot remains available offline after download. Benchmark data is unchanged.

# v3.0.0 · Research radar and reproducible benchmark workbench

Explore the [Atlas workbench](https://dmoliveira.github.io/agent-swarm-atlas/#workbench). The [research radar](https://dmoliveira.github.io/agent-swarm-atlas/radar.html) tracks 170 repositories and 25 arXiv submissions. The weekly discovery job uses a separate branch so metadata stays distinct from reviewed findings.

Replay checks verify saved trials on pushes and pull requests. [Local reproduction](https://github.com/dmoliveira/agent-swarm-atlas/blob/v3.0.0/bench/SQL.md) supports an isolated dashboard built from your own predictions. The release includes the full source bundle, baseline radar snapshot and two CSV summaries.

# v2.4.0 · Interactive architecture designer

Build [a directed workflow](https://dmoliveira.github.io/agent-swarm-atlas/designer.html) of up to twelve workers. Edit handoffs, detect cycles, step through concurrency limits, undo changes and share a link or JSON plan. No model calls are made by the designer.

# v2.3.0 · Cost, reliability and scaling leaderboards

Rank [the measured configurations](https://dmoliveira.github.io/agent-swarm-atlas/leaderboard.html) by full repairs, unseen checks, consistency, p95 latency or resource use. Compare worker counts and enter illustrative token prices. Model sizes and frameworks use separate tables.

# v2.2.0 · Matched framework trials

Compare [216 runs](https://dmoliveira.github.io/agent-swarm-atlas/frameworks.html) of direct Python, LangGraph and LlamaIndex Workflows at one, two and four workers. Inspect the sample vote, timing and raw SQL for every worker. These trials measure one workflow with a shared local 1.5B model.

# v2.1.0 · SQL repair lab with two larger local models

Inspect [48 matched attempts](https://dmoliveira.github.io/agent-swarm-atlas/repairs.html) from Qwen2.5 Coder 1.5B and 3B. Each ticket includes a broken query, the visible sample and four withheld fixtures. The dashboard shows the prompt, reference query, raw response and check outcomes. The synthetic tasks have limited coverage.

# v2.0.0 · Benchmark lab and reproducible local trials

Explore the [benchmark lab](https://dmoliveira.github.io/agent-swarm-atlas/benchmark.html) and [reproduction guide](https://github.com/dmoliveira/agent-swarm-atlas/blob/v2.0.0/bench/README.md). Compare matched outcomes, task-level uncertainty, latency, turns and token use under adjustable budgets.

- Recorded 270 patch selections across 15 configurations, 108 expression-writing trials and 36 separate Git replays.
- Solo and sixteen voters each passed 3/18. Voting used 16× the tokens and 9.1× the median time. Removing examples changed expression passes from 7/54 to 12/54.
- Preserved the superseded rounding trial set and original scores for three valid square expressions. Published corrected results, traces, configuration and validation checks.

These six-task pilots use small local Qwen models. Dollar costs are illustrative. The trials do not establish production performance or rank the 171 directory entries.

# v1.9.0 · Failure atlas and research map

Explore 14 MAST categories and four editorial checks with symptom search, signals, mitigation trials and an interactive map linking all 18 techniques to papers, software, demos and results.

# v1.8.0 · Interactive swarm simulator and economics

Step through four communication layouts, scale one to sixteen workers and estimate how concurrency, retries, memory and cache prices affect latency and cost per accepted task. All defaults are illustrative.

# v1.7.0 · Framework comparison and selection guide

Compare two to five projects with shareable links and six task presets. The 31 supplemental profiles now include stack and usage guidance. A reference index connects all techniques to software or external research code. Missing evidence remains explicit.

# v1.6.0 · Research comparisons and negative results

Choose and swap both methods, preserve the selection by URL and export it as JSON. Eight below-baseline cases and seven additional study summaries are on the Results page.

# v1.5.0 · Results by technique

[Explore the results](https://dmoliveira.github.io/agent-swarm-atlas/results.html) or [open the table](https://dmoliveira.github.io/agent-swarm-atlas/results.html#findings). Compare 42 scores across 11 study tables, change the reference method and filter all 18 techniques by outcome and evidence type. The downloadable CSV and JSON include sources and limitations.

The numbers come from the cited studies. Each chart compares results within a single study. The PASTE entry now cites revision 4, which reports a 28% average reduction in completion time versus vLLM under heavy load for the combined serving system.

# v1.4.0 · Newest first and field notes

Cards and tables now open with the newest first records for software and the newest cited papers for patterns and papers. Sort by update to follow maintenance instead. CSV downloads preserve the displayed filters and order.

[Field notes](https://dmoliveira.github.io/agent-swarm-atlas/notes.html) collect project recommendations, research findings, SDK checks, the evaluation playbook, six hosted options, 13 migration and exclusion notes, methods and resources. Each technique includes the recorded Python output. Software profiles show available installation instructions, release details, credits and pricing sources.

This edition uses the existing December 2026 research snapshot.

# v1.3.0 · Chronological comparison tables

Browse [software](https://dmoliveira.github.io/agent-swarm-atlas/#software/table), [patterns](https://dmoliveira.github.io/agent-swarm-atlas/#patterns/table) and [papers](https://dmoliveira.github.io/agent-swarm-atlas/#papers/table) in chronological order. Switch between cards and tables while keeping search and filters. Each row separates claims, results and practical impact. Select dates for sources and names for deeper reading.

All 171 profiles across 170 repositories now include first records and selected 2026 updates. Evidence ranges from documented features to reported benchmark results. Practical implications are editorial interpretations.

# 🐝 v1.2.0 · 2027 illustrated field guide

[Explore the atlas](https://dmoliveira.github.io/agent-swarm-atlas/) with a new bee emblem, field guide cover and 18 coordination diagrams. The software directory now searches all 171 profiles across 170 repositories. Filter by category and license, or open a paper to review its claims, limitations and Python demonstration.

The edition year is 2027. The underlying survey records evidence through 31 December 2026. The standalone 2026 HTML remains a historical snapshot.

# 🐝 v1.1.0 · Architecture evidence and demos

- Explore 18 techniques with research links, GitHub references, example traces, reported impact, limitations and a proposed experiment for each.
- Run `python3 patterns.py` for all 18 deterministic examples. No dependencies, credentials or model calls are required.
- Browse 31 additional repositories with 2026 activity across runtimes, coordination, memory, evaluation and training. The original 139 repositories and these additions bring the total to 170.
- The MCP Agent Mail entry distinguishes the legacy Python project from its Rust successor and flags the license rider.

Start with ARCHITECTURES.md and ADDITIONS.md in the release ZIP. The two new CSV files are separate from the original 140-profile HTML explorer. Published benchmark results remain author-reported.

# 🐝 v1.0.0 · Agent Swarm Atlas

31 December 2026 · First research snapshot

## Included

- 140 profiles across 139 GitHub repositories, including 79 libraries and SDKs. Each entry links to a 2026 update.
- A chronological field guide, six hosted options and 13 migration or exclusion notes.
- An offline HTML explorer with filters, comparison and CSV export. The release ZIP includes the Markdown guide, playbook, data and examples.
- A practical guide to ownership, parallel workers, recovery and matched evaluation.
- Three Python checks for Strands, OpenAI Agents SDK and LangGraph.

## Getting started

Download the HTML asset for immediate browsing or extract the ZIP and start with README.md. Run `uv run --python 3.12 try_swarms.py` for the coordination examples.

## Limits

Dates are selected evidence records. Coverage is a snapshot of public work. The examples use scripted replies and establish no live-model quality or cost ranking. Review current provider pricing and upstream licenses before deployment.
