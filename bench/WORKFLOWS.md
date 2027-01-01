# Workflow scheduling with delayed tools

## Design fixed before scoring

A team has five worker slots per round. Two branches must finish before it can answer. **Does using the age of tools still running help a scheduler meet more end-to-end deadlines?** Compare Live bounds with Completed mean on the wall-time distribution capped at 60 rounds, charging one worker turn to resume interrupted analysis. The second comparison tests whether protecting analysis from interruption improves timely answers against Live bounds. Hold other choices fixed. Count gains, losses and every extra turn. No policy tuning on these assignments.

### What came from real traces

Source: [SyFI TraceLab v0.0.2](https://github.com/uw-syfi/TraceLab/releases/tag/v0.0.2), Kan Zhu et al., University of Washington SyFI, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [TraceLab project](https://github.com/uw-syfi/TraceLab) documents the timing fields. The [paper](https://arxiv.org/abs/2606.30560) describes an earlier snapshot. The [extraction script](tool_times.py) verifies the compressed file digest, then counts durations only. The adaptation rounds durations up to seconds and pools all tools and providers. The final histogram bucket contains values over 300 seconds. No identifiers, commands, content or per-session data are redistributed.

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
