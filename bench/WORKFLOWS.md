# Workflow scheduling with delayed tools

## Design fixed before scoring

A team has five worker slots per round. Two branches must finish before it can answer. **Does using the age of tools still running help a scheduler meet more end-to-end deadlines?** Compare Live bounds with Completed mean on the wall-time distribution capped at 60 rounds, charging one worker turn to resume interrupted analysis. The second comparison tests whether protecting analysis from interruption improves timely answers against Live bounds. Hold other choices fixed. Count gains, losses and every extra turn. No policy tuning on these assignments.

### What came from real traces

The source is [SyFI TraceLab v0.0.2](https://github.com/uw-syfi/TraceLab/releases/tag/v0.0.2), Kan Zhu et al., University of Washington SyFI, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [TraceLab project](https://github.com/uw-syfi/TraceLab) documents the timing fields. The [paper](https://arxiv.org/abs/2606.30560) describes an earlier snapshot. The [extraction script](tool_times.py) verifies the compressed file digest, then counts durations only. The adaptation rounds durations up to seconds and pools all tools and providers. The final histogram bucket contains values over 300 seconds. No identifiers, commands, content or per-session data are redistributed.

The snapshot contains 665,453 steps and 743,819 tool records. The [aggregate counts](../docs/workflows/timings.json) record two views.

- **Wall** uses elapsed time from emitting the call to observing its result. Of 730,805 finite positive durations, 479,396 were at most one second, 21,052 exceeded 60 seconds and 3,738 exceeded 300. We excluded 13,014 missing or nonpositive values.
- **Effective** takes the reported internal latency when present and wall latency otherwise, then keeps only finite positive values. This gives 600,272 durations. The two populations differ. Comparing them cannot isolate wrapper overhead.

One rounded second maps to one simulated waiting round. This scale is an assumption. Each duration is an independent draw with replacement from the pooled histogram. We do not reproduce original call sequences, correlate waits with job type or model provider differences. Very long waits, errors, human interaction and tool types are pooled. A result unlocks the next stage whatever the original tool outcome. The generator defines the workflows, worker speeds, arrivals and deadlines. A round is not a prediction of real response time.

### Workload and cost

Seeds 3900–3923 each produce 36 workflows in three groups of twelve. Releases are uniform on rounds 1–12, 21–24 and 41–52 respectively. Each group independently shuffles six 18-round and six 32-round windows (release included) against three each of 3, 5, 7 and 9 analysis turns. The schedule must finish all workflows.

1. Plan for one turn. From the following round a tool branch and an analysis branch can run in parallel, with at most one action per branch per round.
2. Launch the tool for one turn. It waits independently for *w* full rounds without consuming slots. Read the result for one turn, no sooner than launch round + *w* + 1. A return is observable at the start of that round even if nobody reads it yet.
3. Analysis needs the known number of useful turns. A gap between two of its turns counts as an interruption. The next allocation to it spends **0, 1 or 3** turns restoring state. Reserve consecutive slots for the rest of the restore and the first useful turn after it. A restore cannot itself be interrupted. Charging a worker slot models setup cost without erasing useful work.
4. Join in one turn, starting no earlier than the round after both branches finish. The join determines deadline success. Work known to be late still runs.

Each assignment needs 360 useful turns. Arrivals and work remain fixed across five delay profiles. **Wall** caps the histogram draw at 60 rounds. **Long** uses the same draw capped at 300. **Smooth** redistributes the Wall sum as evenly as whole rounds permit across that assignment, choosing the remainder positions randomly. **Effective** uses the same quantile of the alternate histogram capped at 60. **Instant** gives a zero-round external wait, preserving the launch and read turns.

### Scheduling rules

Allocate mandatory restore slots first. Then rank available actions and take the highest ranks up to five total slots. FIFO ranks by release and input position. Deadline ranks by absolute deadline, release and position. The other six rules use estimated slack, the rounds left through the deadline minus the shortest remaining time with uninterrupted service. That time includes any plan, the longer remaining branch (including any restore), and the join. Give nonnegative slack first in ascending order. For negative slack use deadline order. Break ties by deadline, release and position. Within each workflow choose the longer branch first. The final action order for ties, FIFO and Deadline is plan, launch, read, analysis, restore and join.

- **Fixed** assumes a four-round wait.
- **Completed mean** averages returned durations so far with one four-round starting observation. Round to the nearest integer, half up.
- **Live bounds** adds each pending call to the same numerator and denominator, imputing the greater of the rounded completed mean and elapsed full wait rounds plus one. Round again. The one-round lower bound follows from the absence of a return at this decision. This is a heuristic, with no claim of unbiased estimation.
- **Near return** adds one simulated bit per pending tool to Live bounds. If at most two waiting rounds remain, cap its estimated remainder at two. Otherwise floor the remainder at three. This assumes tool instrumentation.
- **Protected** uses Live bounds and reserves a slot for each unfinished analysis that ran the round before, preventing interruptions. Slots become available after the analysis finishes.
- **Exact wait** knows each released workflow's actual duration ahead of time. This diagnostic still follows the same greedy ranking and cannot see future arrivals.

Use the estimate as the full duration before launch. While a tool is pending, subtract completed waiting rounds and floor the estimated remainder at one. Each assignment starts with fresh history. All decisions in a round see the same information.

### Measures

For each of the 120 combinations score 864 paired workflows. Report deadline counts by window, matched gains and losses, P95 flow (release through join), P95 difference between branch finish rounds, which branch finished last, late rounds, interruptions, setup turns, and extra turns at equal or better on-time accuracy. Use nearest-rank percentiles. Compare with the matched host evaluator on primary schedules. Timely completion is a binary outcome. No token, dollar or model-quality measurements are implied.

For the primary differences report counts by assignment and a 95% percentile interval for the total deadline difference. Resample 24 whole assignments with replacement 10,000 times using seed 3971. The same random draws recur across conditions. Treat the remaining comparisons as sensitivity checks. On the Completed mean schedule, score both forecasts at the same launches against actual durations, counting signed and absolute errors. This separates forecast quality from schedule changes.

## Findings

[Replay the workflow](https://dmoliveira.github.io/agent-swarm-atlas/workflows.html) · [Design before scoring](https://github.com/dmoliveira/agent-swarm-atlas/tree/61006a1/bench) · [All 120 settings](../docs/workflows/summary.csv)

**The cost of resuming interrupted work changed which rule to choose.** With one setup turn, Protected met 768 of 864 deadlines while Live bounds met 630. With free restarts, Live bounds led 776 to 768. Using elapsed time to adjust estimates did little for deadline counts in the primary comparison. Both findings describe this simulated task mix.

### What did the unfinished calls tell us?

The [primary comparison](https://dmoliveira.github.io/agent-swarm-atlas/workflows.html?policy=live&reference=done#lab) kept the same scheduling rule and varied the wait forecast. Live bounds gained 42 deadlines and lost 47 against Completed mean. The net difference was **−5** with a paired 95% bootstrap interval of **−15 to +5** across 24 assignments. These data do not establish a deadline benefit. Live bounds also used 20 more setup turns in total. On 106 workflows it spent extra turns at equal or better deadline accuracy.

At the [same 864 launches](https://dmoliveira.github.io/agent-swarm-atlas/workflows.html?policy=live&reference=done#forecast) on the Completed mean schedule, Live bounds reduced average underestimation but missed by more in absolute terms. It came closer 101 times, moved further away 307 times and tied 456 times. Running tools provide a lower bound on their own duration. Using that lower bound to raise expectations for the next call can hurt when most new calls finish quickly.

| Forecast | Mean signed error in rounds | Mean absolute error in rounds |
| --- | ---: | ---: |
| Completed mean | −3.30 | 5.46 |
| Live bounds | −2.35 | 5.96 |

### Protecting work after it starts

The [secondary comparison](https://dmoliveira.github.io/agent-swarm-atlas/workflows.html#compare) kept the Live bounds estimator and let analyses keep their slots. Protected gained 140 deadlines and lost two against Live bounds. Its net improvement of **138** corresponds to 16.0 percentage points. It improved the deadline count in every assignment, with a paired 95% bootstrap interval of +121 to +156. Both intervals quantify variation within this generator.

| Schedule | Timely / 864 | Short / 432 | Long / 432 | Interruptions | Setup turns | P95 flow | P95 gap | Tool last | Extra work¹ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| FIFO | 603 | 219 | 384 | 40 | 40 | 56 | 39 | 167 | 9 |
| Deadline | 730 | 368 | 362 | 107 | 107 | 58 | 37 | 166 | 17 |
| Fixed | 627 | 310 | 317 | 1,199 | 1,199 | 73 | 51 | 142 | 146 |
| Completed mean | 635 | 313 | 322 | 1,159 | 1,159 | 72 | 51 | 144 | 0 |
| Live bounds | 630 | 315 | 315 | 1,179 | 1,179 | 72 | 51 | 140 | 106 |
| Near return | 642 | 318 | 324 | 1,199 | 1,199 | 72 | 50 | 125 | 144 |
| Protected | 768 | 389 | 379 | 0 | 0 | 65 | 52 | 494 | 0 |
| Exact wait | 718 | 355 | 363 | 961 | 961 | 90 | 50 | 136 | 132 |

¹ Extra work counts workflows using more turns for equal or better deadline accuracy than Completed mean. Short and long windows have 18 and 32 rounds. Flow includes release and join. Gap counts the rounds between the last useful analysis turn and reading the tool result. Tool last includes any wait for a worker to read it.

All rules used 8,640 useful turns. Protected used no setup turns. Live bounds used another 1,179, for 9,819 in all. Protecting work also changed the order of service. The difference in timely completions cannot be attributed solely to those saved turns. Compared with Live bounds, Protected reduced P95 flow from 72 to 65 rounds but increased P95 gap from 51 to 52. The tool branch finished last in 494 workflows instead of 140. The simpler Deadline rule met 730 deadlines and had lower P95 flow than Protected at 58 rounds.

The [matched evaluator](../docs/workflows/efficiency.json) flags individual deadline regressions even for winners on aggregate. Its token fields are zero because the simulator made no inference calls. Elapsed time and monetary costs are unknown.

### Three replays worth inspecting

- [Assignment 19, workflow 21](https://dmoliveira.github.io/agent-swarm-atlas/workflows.html?round=28#trace) needed nine analysis turns and two waiting rounds. Live bounds restored it in rounds 28, 31, 34 and 81, then joined in round 85. Protected ran the analysis in rounds 26–34 and joined in round 37, before its round 40 deadline.
- [Assignment 17, workflow 29](https://dmoliveira.github.io/agent-swarm-atlas/workflows.html?batch=17&job=29&round=55#trace) shows the opposite outcome. Protected delayed launch until round 72. Live bounds launched at 55 and joined on the deadline at 60. The tool took one round under both rules.
- [Assignment 15, workflow 1](https://dmoliveira.github.io/agent-swarm-atlas/workflows.html?batch=15&job=1&round=33#trace) required six restores under Live bounds. Its analysis finished in round 76 and it joined at 77, versus round 37 under protection.

### Vary both the timing distribution and the cost

[Change the compared schedules and metric](https://dmoliveira.github.io/agent-swarm-atlas/workflows.html#matrix). Each cell is Protected minus Live bounds in on-time answers. Positive numbers favor protecting analysis. The same 864 workflows run in each cell.

| Delay profile | Free | One setup turn | Three setup turns |
| --- | ---: | ---: | ---: |
| Wall | -8 | +138 | +233 |
| Smooth | -5 | +137 | +233 |
| Long | -8 | +138 | +233 |
| Effective | -5 | +135 | +241 |
| Instant | +2 | +160 | +249 |

Protected led in every setting with positive restoration cost. Its four losses were all in free-restart settings. It never restores an analysis, so its schedules stay identical as the price changes. At three setup turns, Live bounds incurred 862 interruptions and paid 2,586 turns under Wall. Each interruption cost more even as their count fell.

**The distribution mattered even at equal totals.** Wall and Smooth each contain 5,031 rounds of external waits across the 864 workflows. With Protected, smoothing raised timely completions from 768 to 840 and lowered P95 flow from 65 to 32. Raising the Wall cap from 60 to 300 changed 35 draws and raised total waits to 7,499. The number on time stayed at 768 but cumulative lateness grew from 3,385 to 5,838 rounds. Summed external wait can overlap across jobs. It is not elapsed run time.

### Reading and limitations

- [Loom](https://arxiv.org/abs/2612.15709) prioritizes traffic on a workflow’s critical path. The lab models contention for worker slots.
- [Stint](https://arxiv.org/abs/2611.20106) addresses the cost of resuming preempted requests. Our protection rule cannot be interrupted after starting an analysis. The real system manages snapshots and readmission.
- [Ask the Tool](https://arxiv.org/abs/2609.18849) studies progress signals. A simulated two-round hint in this lab is a different intervention from the paper’s cache decisions.
- [TraceLab](https://arxiv.org/abs/2606.30560) informed the timing distributions. The [public release](https://github.com/uw-syfi/TraceLab/releases/tag/v0.0.2) is larger than the study’s original snapshot.
- [ConServe](https://arxiv.org/abs/2606.01839) explores conversation-level placement. The lab protects one branch of a workflow, without modeling GPU memory.

[Browse the five studies and follow-up questions](https://dmoliveira.github.io/agent-swarm-atlas/results.html?lab=workflows&view=table#research). These papers use different systems, costs and endpoints. None of their performance figures is an Atlas replication.

A practical next check is to vary the protection period, limit concurrent tools and replay correlated bursts from held-out sessions. Full protection may perform differently with unequal worker speeds, cancellations, scarce external connections or much longer analyses. No rule here receives future arrivals. Exact wait gets duration information at release, which makes it a diagnostic rather than an optimum.

## Reproduction

Python 3.12 and the standard library are sufficient. The published histogram makes the complete replay available offline. From the repository root run

```sh
python3 tests/check_workflows.py
python3 bench/workflow_report.py
# Optional paired host checks
python3 bench/workflow_report.py --tool /path/to/evaluate_efficiency.py
```

To regenerate the input histogram from the licensed public dataset, use the pinned compressed release outside the checkout. The extractor validates its SHA-256 before reading the timing fields.

```sh
scratch=$(mktemp -d)
curl -fLsS https://github.com/uw-syfi/TraceLab/releases/download/v0.0.2/syfi_coding_trace.jsonl.gz -o "$scratch/trace.jsonl.gz"
python3 bench/tool_times.py "$scratch/trace.jsonl.gz"
git diff --exit-code -- docs/workflows/timings.json
```

- [Protocol](../docs/workflows/protocol.json) records assignments, delays, seeds, policies, restart costs and the character key. Each assignment contains 36 workflows in input order.
- [Traces](../docs/workflows/traces.json) store the chosen actions by profile, cost, rule, assignment and round. Each two-character pair maps the first character through the protocol’s ID string to a workflow. The second is P (plan), L (launch), R (read), X (analysis), H (restore) or J (join). An empty string means all slots were idle. Round numbers begin at one. The object also includes forecast errors and paired assignment differences.
- [Independent audit](../tests/check_workflows.py) rebuilds the CSV and traces, reconstructs scheduling priority at each round and tests dependency barriers, slot limits, timing, forecast visibility, restoration charges and paired counts. The [summary](../docs/workflows/summary.csv) uses Completed mean as the fixed reference. The browser recomputes gains, losses and extra-turn counts for any selected reference.
