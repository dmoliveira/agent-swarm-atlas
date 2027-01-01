# Limited tool concurrency and adaptive interruption protection

## Design fixed before scoring

**Does giving a waiting tool a worker slot justify interrupting an analysis?** Compare Adaptive with Protected on the ordered samples, two concurrent tool calls and a one-turn restart cost. Compare Adaptive with Guarded launch as a separate check on the effect of interrupting protected work. The first contrast changes both launch order and protection. The second holds launch priority fixed. Keep the entire sample and report sensitivity to removing each assignment in turn.

### Inputs and attribution

[SyFI TraceLab v0.0.2](https://github.com/uw-syfi/TraceLab/releases/tag/v0.0.2), Kan Zhu et al., [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [extractor](sequence.py) checks the compressed release digest and keeps finite positive wall durations with an emission time. Group by provider, pseudonymous user and session within the public release. From the 2,666 groups with at least 36 such calls, sample 24 without replacement using seed 4001, in first-appearance order. Within each, sort by emission time with file order breaking ties. Draw a uniformly positioned block of 36 consecutive eligible calls. Round up to seconds, cap at 60 and keep only those durations in the [adapted data](../docs/capacity/waits.json). No session labels, timestamps, identifiers, prompts or tool contents are published.

Use one waiting round per rounded second as in [v3.9](WORKFLOWS.md). All profiles reuse the same 7,747 rounds of waits, one workflow per draw, and the same 24 sets of 36 jobs from v3.9. Three sampled blocks have only one-round waits. One has only 60-round waits. Do not drop these cases.

- **Ordered** assigns the sampled sequence to jobs in release order, then input order. Job scheduling can change launch order. This preserves local ordering of assigned durations without replaying the original arrival times, dependencies or tool types.
- **Shuffled** permutes durations within each assignment using seed 4100 plus the zero-based assignment index. The mapping to jobs changes, including which deadline gets which wait. One permutation is a sensitivity check.
- **Burst** puts the longest waits closest to release round 22, breaking ties in release order then input order. This is a constructed stress test.
- Describe neighboring waits with the sum of squared differences divided by 840 adjacent pairs. Lower values mean adjacent waits tend to be closer. Do not infer that every trace is correlated.

### Shared resources

Retain the five worker slots and fork/join workflow from v3.9. A one-turn plan unlocks parallel work on the next round. The first branch launches a tool, waits externally for its assigned duration and uses one turn to read the result. The second needs 3, 5, 7 or 9 useful analysis turns. A final one-turn join must follow both. Each branch may consume one worker slot per round. Charge 0, 1 or 3 setup turns to resume an interrupted analysis. Setup reserves its remaining turns and the first useful turn immediately after it. The 18- and 32-round deadlines include release and join.

A separate pool allows 1, 2, 4 or 36 in-flight tools. A launch needs both a worker and a tool slot. Occupy the tool slot on launch and throughout the wait. Release it at the start of the return round, even if the result is read later. Skip blocked launches and use available workers for other eligible actions. A pool of 36 cannot bind in this fixture. Never cancel late jobs.

### Scheduling rules

Except Deadline, all use the [Live bounds ordering](WORKFLOWS.md#scheduling-rules) from v3.9, estimating duration from completed and still-running calls. It has no access to future waits. No estimate includes future tool-queue delays. Allocate mandatory restores before any discretionary work. When the rule prioritizes a launch, choose the oldest completed plan that has yet to launch, breaking ties by deadline and input order. Give it one slot before normal ranking if both resources are free.

1. **Deadline** orders by earliest deadline with no discretionary protection.
2. **Live bounds** reconsiders every analysis after each useful turn.
3. **Three turns** protects an analysis until it has had three consecutive useful turns, then allows a scheduling decision at every multiple of three. The counter starts over after interruption.
4. **Protected** keeps each started analysis running until completion.
5. **Launch first** prioritizes one eligible launch without protecting running analyses.
6. **Guarded launch** protects running analyses and prioritizes one launch if there is a spare worker.
7. **Adaptive** uses Launch first at zero restart cost. Otherwise use Guarded launch with one exception. If all workers are reserved, a tool slot is free and the oldest launch has waited at least the restart cost in full rounds since its plan, yield one protected analysis slot. Select the latest deadline, then most work left, then highest index. Mandatory restores never yield.

### Measures

Cross the three delay profiles, four tool limits, three costs and seven rules. Report on-time joins out of 864, matched gains and losses, setup turns, extra turns at equal or better deadline outcome, P95 flow and P95 wait from plan completion to launch (excluding the two action rounds). Track tool slot occupancy and wall rounds when an eligible launch waits at a full pool. Define utilization over the whole run, including idle and drain rounds. A permit stays occupied for the launch plus the external wait. Track the number of times Adaptive yields a reserved analysis slot to a launch.

For each primary contrast, bootstrap the total matched change in deadlines using 10,000 resamples of 24 assignments with replacement, seed 4071, nearest-rank 95% percentile interval. Report all paired deltas and their leave-one-assignment-out totals. Apply the host evaluator using useful and setup turns together. Report regressions even if the aggregate improves. As a control, reproduce the v3.9 Wall schedules for Deadline, Live bounds and Protected at all three costs using the old waits and 36 permits.

The architecture guide uses a transparent lookup. For the current matched setting it can maximize on-time answers, minimize P95 flow, or minimize setup. Break ties by more deadlines, fewer setup turns, lower P95 flow, then declaration order. This is a retrospective comparison over seven tested rules, with no predictions for new workloads. Architecture and library suggestions outside the scheduling table are editorial starting points.

## Findings

[Open the Concurrency lab](https://dmoliveira.github.io/agent-swarm-atlas/capacity.html) · [Review the design frozen before scoring](https://github.com/dmoliveira/agent-swarm-atlas/commit/794e904) · [Use the architecture guide](https://dmoliveira.github.io/agent-swarm-atlas/guide.html)

**Prioritizing launches was expensive in the main setting.** Under sampled waits, two permits and one setup turn, keeping analyses running without prioritizing launches met the most deadlines. Giving the oldest tool priority only when a worker was free lost 45 deadlines net. Letting the tool interrupt a busy worker earned seven back. The other metrics tell a different story. Both launch-prioritizing variants reduced P95 flow by three rounds and P95 queuing by five.

| Rule | On time / 864 | Gained / lost vs Protected | P95 flow | P95 queue | Setup turns | Extra work¹ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Protected | 535 | 0 / 0 | 265 | 233 | 0 | 0 |
| Three turns | 511 | 15 / 39 | 263 | 240 | 371 | 270 |
| Adaptive | 497 | 20 / 58 | 262 | 228 | 12 | 12 |
| Guarded launch | 490 | 18 / 63 | 262 | 228 | 0 | 0 |
| Deadline | 468 | 13 / 80 | 263 | 233 | 185 | 135 |
| Live bounds | 450 | 12 / 97 | 263 | 234 | 850 | 365 |
| Launch first | 429 | 11 / 117 | 262 | 228 | 782 | 338 |

¹ Workflows using additional turns at equal or better binary deadline outcome. The [matched evaluator](../docs/capacity/efficiency.json) flags every alternative against Protected for losing at least one previously timely job. Against Guarded launch, Adaptive gained seven, lost none and used 8,652 turns versus 8,640. **All 12 jobs with extra work count as turn regressions under the equal-or-better outcome rule.** No tokens, inference time or prices were measured. Zeros in the evaluator’s token fields reflect an empty model trace.

### Does one session explain the difference?

| Adaptive compared with | Net deadlines | Paired 95% interval | Better / tied / worse assignments | Range omitting any one assignment |
| --- | ---: | ---: | ---: | ---: |
| [Protected](https://dmoliveira.github.io/agent-swarm-atlas/capacity.html#sample) | −38 | −66 to −13 | 3 / 11 / 10 | −40 to −30 |
| [Guarded launch](https://dmoliveira.github.io/agent-swarm-atlas/capacity.html?reference=guard&batch=13#sample) | +7 | 0 to +18 | 3 / 21 / 0 | +2 to +7 |

The net change keeps its sign after removing any single assignment in either contrast. The second interval reaches zero. The seven gains came from assignments 11, 13 and 17, split 1, 5 and 1. These are descriptive checks on a small, session-level sample. Resampling individual jobs would ignore the resource contention that links their outcomes.

**A closer look at assignment 13.** The two launch-prioritizing schedules agreed for 49 rounds. At round 50 Adaptive paused job 29 to start job 15’s tool. Guarded launch waited until round 53. Job 29 spent round 57 restoring state. Its analysis ended at 63 instead of 55 but its own tool launched at 61 instead of 64, letting it finish on deadline at 74. [All five recovered deadlines](https://dmoliveira.github.io/agent-swarm-atlas/capacity.html#case) reflect changes across the whole queue. This example was selected after scoring. Protected still did better overall in this assignment, with 27 on time against 20 and 15.

### Sensitivity to the available slots

All numbers below use sampled order and one setup turn. The ranking changes even with worker count fixed at five.

| Tool slots | Protected | Three turns | Guarded launch | Adaptive | Adaptive interruptions | Best deadline count |
| ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | 378 | 386 | 329 | 354 | 17 | Three turns |
| 2 | 535 | 511 | 490 | 497 | 12 | Protected |
| 4 | 597 | 581 | 573 | 575 | 8 | Protected |
| 36 | 718 | 683 | 721 | 721 | 0 | Guarded launch and Adaptive |

With one tool slot, Three turns gained 26 deadlines and lost 18 against Protected. It required 291 setup turns. **244 workflows spent more turns for equal or better outcomes.** At 36 permits the two launch-prioritizing protected rules produced the same totals without any interruptions. At zero restart cost Adaptive and Launch first produce identical schedules by construction.

Across all [36 combinations](https://dmoliveira.github.io/agent-swarm-atlas/capacity.html#sweep), the guide’s tie-break picks Protected for deadlines 17 times, Live bounds seven, Guarded launch seven, Three turns three and Launch first twice. These combinations share jobs and are equally weighted for display. Their frequencies have no interpretation as probabilities of winning in deployment.

### Changing the order of waits

| Order | Mean squared change (rounds²) | Protected on time | Protected P95 flow | Guarded launch on time | Adaptive on time |
| --- | ---: | ---: | ---: | ---: | ---: |
| Sample order | 322.081 | 535 | 265 | 490 | 497 |
| Shuffled | 305.499 | 515 | 244 | 471 | 481 |
| Burst | 58.454 | 549 | 307 | 507 | 509 |

At two permits and one setup turn, moving long waits toward round 22 raised the Protected deadline count by 14 while worsening P95 flow by 42 rounds. The sampled order was slightly rougher than the single shuffle. It would be misleading to describe this sample as a strongly clustered workload. Every profile consumed 8,611 tool slot-rounds, including 864 launches. Changing the assignment of waits also changes their pairing with release times and deadlines. The contrast cannot isolate serial correlation.

### Limits and next check

Five identical worker slots, equal worker turn lengths, one tool pool and guaranteed successful returns are simplifying assumptions. The long blocks can dominate P95 values. Real tool identity, permissions, timeouts, retries, worker affinity and cancellation are absent. A one-second tool duration becomes one modeled round, with no measured mapping from a worker turn to real seconds. No library or model was run in this study.

Before choosing a deployment policy, keep tool type and actual arrivals together, use multiple within-session permutations, and evaluate on held-out sessions. Compare worker-side restore costs, total deadline misses, regressions by urgency and P95 queue time. Preserve the single-policy baseline even when a new rule wins an aggregate.

## Reproduce

From the repository root, Python 3.12 and the standard library are enough for the offline replay.

```sh
python3.12 tests/check_capacity.py
```

The test regenerates every schedule and summary, checks the 216 prior Wall controls and independently accounts for worker turns, restores, tool occupancy, queues, matched gains, losses and extra work. It also checks all five rows in the worked example against the action logs. The published summaries cover 252 rows, 6,048 schedules and 217,728 workflow completions. These are repeated observations of the same 864 jobs.

- [Rounded durations](../docs/capacity/waits.json) and [fixed assignments](../docs/capacity/protocol.json) contain all inputs. To regenerate the durations separately, run `python3.12 bench/sequence.py /path/to/syfi_coding_trace.jsonl.gz` on the cited v0.0.2 download. The extractor requires the pinned SHA-256.
- [Scheduler](capacity.py) and [report generator](capacity_report.py) rebuild the [CSV](../docs/capacity/summary.csv), [paired data](../docs/capacity/summary.json) and [action sequences](../docs/capacity/traces.json). Run `python3.12 bench/capacity_report.py` to refresh them. Add `--tool /path/to/evaluate_efficiency.py` to refresh the optional evaluator output.
- The JSON key is `order/limit/cost/rule`. In `details` each assignment gives on-time jobs, setup turns, full-and-queued rounds and elapsed rounds. In the action sequences each list entry is one round, starting at 1. Read two characters at a time. The first indexes the protocol’s `ids` string and the second is P for plan, L for launch, R for read, X for analysis, H for restore or J for join. The UI shows one-based job and assignment numbers. An empty string is an idle round.
