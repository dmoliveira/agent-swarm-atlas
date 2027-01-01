# What is a late result worth?

## Protocol before scoring

A team has more work than it can finish during a burst. Can it recover by correcting its estimates as jobs finish? What does it give up if it reserves two slots for older work? The primary comparison is **Corrected vs Value per turn under drift and a capacity dip**. Test the hypotheses that correction improves retained value and that protected slots shorten recovery relative to correction alone. Also report lost deadlines and the performance of standard jobs. Freeze the schedules and inputs before scoring. Use no tuning or selection on these twenty new synthetic assignments.

### Work and overload

This follow-up to the [Dispatch lab](DISPATCH.md) changes the unit of service. A job between two agents takes a hidden number of serial turns. A turn consumes one worker slot for one round. A job can use at most one slot in a round. There is no switching penalty, cancellation, retry or model call. Keep every job until completion, counting time from release. Jobs are independent. The agent names identify endpoints and do not constrain which worker supplies the slot.

- Seeds 3800–3819 each give three groups of 42 jobs, one for each directed pair of seven agents. Independently shuffle pairs, durations and classes. Each duration of 2, 3, 4, 5, 7 or 11 occurs seven times per group. Each of two deadline windows (12 and 26 rounds including release) has seven high-value jobs and fourteen standard ones. Deadlines reveal no extra duration information.
- Draw releases uniformly over rounds 1–30, 41–49 and 81–110 respectively. The second group creates a burst. Each assignment needs 672 turns. Each of three profiles offers 720 slots over 120 rounds, in 40-round blocks of 8/2/8 (dip), 6/6/6 (flat) or 9/0/9 (outage). Lose unused slots. Supply six per round after round 120 until empty.
- The **exact** signal exposes true work as a diagnostic. **Blind** always predicts five. **Jitter** adds a uniformly sampled integer from −2 to 2. **Drift** uses the same noise but subtracts three more turns from round 41 onward. Floor estimates at one. Only the forecast changes. Each comparison reuses the same jobs, outcomes of the random draws and slot profile. This deliberate error model does not measure a deployed predictor.

### Rules

At the start of a round, release new jobs and rank all open jobs. Give one turn each to as many as fit. For estimates, subtract turns already served from forecast plus any correction, flooring the remaining work at one. Earliest projected finish equals the current round plus remaining work minus one. Break ties by earliest deadline, then release and input order, except FIFO which uses release and input order only.

1. **FIFO** serves the oldest release first.
2. **Deadline** takes the earliest deadline.
3. **Reachable due** prioritizes jobs whose projected finish meets their deadline, then uses deadline order within each group.
4. **Shortest** prioritizes least predicted remaining work.
5. **Priority** serves high-value jobs first, with deadline order in each class.
6. **Value per turn** sorts by descending projected points divided by predicted remaining turns. Score the projected finish as though the job gets uninterrupted service. This greedy rule offers no guarantee of optimality.
7. **Corrected** uses the same ratio but adds the mean signed error (actual minus initial forecast) of the last 12 completions in that run, or all completions so far if fewer. Round to the nearest integer, ties to even, and clip to −3 through +3. Start at zero. Observe completions in service order only after the entire round is chosen. Fast jobs can bias this sample.
8. **Reserve two** uses Corrected. From round 81, move up to two open jobs released by round 80 to the front, keeping their rank order. Other old jobs still compete for the remaining slots. The rule knows the recovery boundary by design.

### Scoring

Award 4 points for a timely high-value job and 1 for a timely standard one. Subtract one twelfth of the award per round late until zero. Sum in integer twelfths before converting to points. The full 2,520-job pool is worth 5,040 points in each condition. These are hypothetical preferences. Reprice the fixed schedules at weights from 1 through 8 and grace periods of 0, 6, 12 or 24 rounds as sensitivity tests. Zero grace gives no partial credit. Changing the score leaves the scheduling rule unchanged.

Report retained points and on-time counts by class, matched gains and losses, zero-credit jobs, P95 flow from release through completion, longest pause, total lateness and remaining work at round 120. Recovery counts rounds **after round 80** until every job released by then has finished, including the earlier group. Report the median and maximum across assignments. Track the final group separately to expose displaced work. Compare points within each seed before aggregating. Report primary paired differences with a 95% percentile interval from 10,000 resamples of the twenty whole assignments (seed 3871). Use nearest ranks for percentiles. Repeat across forecast and capacity combinations as sensitivity checks, without treating repeated fixtures as independent evidence. Flag extra turns at equal or better on-time accuracy using the matched host evaluator.

### Research behind the questions

- [Li et al. · TAO](https://arxiv.org/abs/2610.37230) combine expected tool readiness, cache credits and token costs for agent placement. Our score varies with lateness, independently of cache state.
- [Tan et al. · PackServe](https://arxiv.org/abs/2609.33224) predict latency under competing work to trade headroom against resource usage. Here the slot profiles are prescribed.
- [Wang et al. · SMetric](https://arxiv.org/abs/2607.08565) study session-level balance and when to move follow-ups. This simulation tracks new arrivals and unfinished jobs separately.
- [Zheng et al. · TIE](https://arxiv.org/abs/2604.00499) use tail probabilities to account for uncertainty in output length. Their [author code](https://github.com/HyZheng-WHU/TIE) implements a richer predictor than this controlled bias experiment.
- [Huang et al. · ProServe](https://arxiv.org/abs/2512.12928) evaluate priority-weighted gain. The Atlas chooses its own point values and decay curve.

These studies motivate the questions. The experiments here do not replicate their results.

## Results

[Explore the Value lab](https://dmoliveira.github.io/agent-swarm-atlas/value.html) · [Design frozen before scoring](https://github.com/dmoliveira/agent-swarm-atlas/tree/51a6465/bench) · [All 96 comparisons](../docs/value/summary.csv)

**Correcting forecasts improved the weighted score while fewer jobs met their deadline.** This happened when the middle group arrived during a capacity dip and the estimates became systematically low. The conclusion depends on the relative value of the two classes. Accounting for that dependence is more useful here than choosing a single winner.

### Main comparison

Every row covers 840 high-value and 1,680 standard jobs, with 840 jobs in the final group. Gained and lost count matched deadlines against Value per turn. Clear is the median number of rounds after round 80 until all earlier jobs finish.

| Schedule | Points / 5,040 | Timely | High | Standard | Final group | Gained / lost | Clear | P95 flow | Worst pause |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| FIFO | 3,190.67 | 1,376 | 460 | 916 | 414 | 97 / 644 | 22.5 | 49 | 48 |
| Deadline | 3,339.08 | 1,371 | 467 | 904 | 442 | 89 / 641 | 22 | 50 | 48 |
| Reachable due | 3,763.00 | 1,872 | 629 | 1,243 | 840 | 161 / 212 | 52 | 79 | 78 |
| Shortest | 3,926.67 | 1,894 | 624 | 1,270 | 721 | 160 / 189 | 51 | 61 | 82 |
| Priority | 4,076.42 | 1,441 | 741 | 700 | 420 | 71 / 553 | 29 | 56 | 58 |
| Value per turn | 4,312.25 | 1,923 | 754 | 1,169 | 803 | 0 / 0 | 53 | 79 | 81 |
| Corrected | 4,342.83 | 1,915 | 773 | 1,142 | 808 | 32 / 40 | 53.5 | 79 | 83 |
| Reserve two | 4,306.58 | 1,872 | 770 | 1,102 | 765 | 29 / 80 | 52 | 77 | 79 |

**Corrected vs Value per turn.** The gain was 30.58 points out of 5,040 possible, or 0.61 percentage points of the available value. The difference was positive in 14 assignments, zero in two and negative in four. The paired 95% bootstrap interval for the total was +12.33 to +50.33 points. Correction recovered 32 deadlines but lost 40. The net changes were +19 high-value and −27 standard completions. Eleven more jobs earned zero credit, total lateness rose by 361 rounds, and P95 flow stayed at 79 rounds.

**Reserve two vs Corrected.** Median clearance fell by 1.5 rounds and the slowest assignment cleared in 53 rounds instead of 56. Total lateness fell by 1,675 rounds. All 43 lost deadlines belonged to the final group. There were no recovered deadlines. All twenty assignments earned fewer points. The total change was −36.25 points with a paired 95% interval of −42.83 to −29.92. Earlier clearance can make sense for a queue that must empty before another operation starts. The score here gives no separate reward for emptying it.

All eight schedules used 13,440 turns each. The [matched checks](../docs/value/efficiency.json) flag lost passes. There were no extra turns at equal or better accuracy. The zero token fields represent a simulation with no model calls. Control overhead and dollar costs were not measured.

### When the preference reverses

[Reprice the same jobs](https://dmoliveira.github.io/agent-swarm-atlas/value.html?weight=1#lab). The table shows Corrected minus Value per turn in points. The weight multiplies high-value jobs only. With 12 rounds of credit, high-value jobs added 151 twelfths before weighting while standard jobs lost 237 twelfths. At weight *w*, the total difference is **(151w − 237) / 12**. The schedules tie at 237/151, about 1.57. A different grace period moves that threshold.

| Credit reaches zero | Equal weights | 2× | 4× | 8× | Tie near |
| --- | ---: | ---: | ---: | ---: | ---: |
| Immediately after the deadline | −8.00 | +11.00 | +49.00 | +125.00 | 1.42× |
| 6 rounds late | −4.50 | +10.67 | +41.00 | +101.67 | 1.30× |
| 12 rounds late | −7.17 | +5.42 | +30.58 | +80.92 | 1.57× |
| 24 rounds late | −9.13 | +1.17 | +21.75 | +62.92 | 1.89× |

The schedules used the original 4× weight and 12 rounds throughout. Rescoring answers which recorded order a reader prefers. It does not reveal what a scheduler optimized for another weight would do.

### Two jobs that changed sides

- [Assignment 9, job 72, A → E](https://dmoliveira.github.io/agent-swarm-atlas/value.html?batch=9&job=72#trace) arrived in round 45 with nine predicted turns and needed eleven. With correction it ran in rounds 60–70 and finished exactly on its deadline. Without correction it ran in rounds 125–135. The high-value job gained four points.
- [Assignment 5, job 61, E → F](https://dmoliveira.github.io/agent-swarm-atlas/value.html?batch=5&job=61#trace) arrived in round 48 with one predicted turn and needed three. Without correction it finished in round 57, ahead of its round 59 deadline. With correction it finished in round 118. The standard job lost one point.

These are deliberately contrasting examples. Changes in earlier scheduling decisions can affect every job still waiting. A single estimate adjustment cannot explain the entire difference.

### Forecast and capacity sensitivity

[Switch the comparison metric](https://dmoliveira.github.io/agent-swarm-atlas/value.html#matrix). Each row holds the work and the capacity profile fixed. The first two differences compare Corrected with Value per turn. The last three compare Reserve two with Corrected.

| Estimate | Capacity | Correction Δ points | Δ deadlines | Reservation Δ points | Δ median clear | Δ final deadlines |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Drift | Dip | +30.58 | -8 | -36.25 | -1.5 | -43 |
| Drift | Flat | +15.75 | +11 | -1.17 | +0 | -2 |
| Drift | Outage | +0.92 | +2 | -20.33 | -1 | -32 |
| Jitter | Dip | +3.50 | -3 | -38.00 | -2 | -44 |
| Jitter | Flat | -1.83 | +4 | -2.00 | -0.5 | -3 |
| Jitter | Outage | +0.00 | +0 | -20.42 | -1 | -31 |
| Fixed guess | Dip | -4.67 | +11 | -22.08 | -0.5 | -37 |
| Fixed guess | Flat | -10.17 | -4 | -1.17 | +0 | -6 |
| Fixed guess | Outage | -11.00 | +0 | -5.50 | +0.5 | -19 |
| Perfect | Dip | +0.00 | +0 | -34.25 | -3 | -41 |
| Perfect | Flat | +0.00 | +0 | -2.17 | +0 | -6 |
| Perfect | Outage | +0.00 | +0 | -21.00 | -1 | -32 |

Correction earned more points in four settings, tied in four and lost in four. Under perfect estimates, completed work supplies no new correction. Under a fixed five-turn guess, correction reduced value in all three profiles. A pool of recent completions can overrepresent short jobs. The study does not isolate that mechanism.

Reserving slots reduced median clearance in eight settings, tied in three and increased it in one. It cost points and final-group deadlines in all twelve. The identical assignments across rows make these sensitivity checks dependent. The intervals above quantify resampling of this generator's assignments only. They cannot establish production reliability or revenue.

### Where to test next

Vary the traffic generator itself. Include dependent tool calls and return delays, use forecasts collected before the evaluation period, and charge for interrupted work. Compare correction from completed jobs against a rule that also uses unfinished jobs already beyond their estimate. Keep the unweighted deadlines and lost jobs visible alongside any value score.

## Reproduction

Run from the repository root with Python 3.12 or newer. The simulation uses only the standard library.

```sh
python3 tests/check_value.py
python3 bench/value_report.py
# Optional comparison using the host evaluator
python3 bench/value_report.py --tool /path/to/evaluate_efficiency.py
```

- [Inputs](../docs/value/protocol.json) list jobs in each assignment. Job numbers on the site start at one. The saved schedules use zero-based indices. A job's original forecast follows the four rules above.
- [Traces](../docs/value/traces.json) contain ordered picks for every round, grouped by estimate, capacity and rule. An empty list means no service. The contrasts object includes the twenty paired differences in twelfths for each primary contrast and the bootstrap intervals.
- [Summary](../docs/value/summary.csv) stores point totals in twelfths as well as rounded decimals. The gain and loss columns use Value per turn as their reference. The site recalculates these counts for any selected reference.
- [Independent replay](../tests/check_value.py) rebuilds both files, checks decisions using integer priorities and completed-job feedback, and verifies that future arrivals, supply changes and hidden durations cannot change picks before they become observable in the tested cases.
