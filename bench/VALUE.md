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
