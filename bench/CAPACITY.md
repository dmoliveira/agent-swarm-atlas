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
