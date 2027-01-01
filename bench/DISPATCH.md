# Adapting to changing capacity · protocol before scoring

## Design

When service capacity drops and returns, should agents keep prioritizing the earliest deadline, switch rules, or protect work that has waited too long? This is a deterministic follow-up to the [shared queue study](QUEUES.md). It models packet scheduling, with no model inference, live traffic, cancellations or retries.

- Every schedule has **three cohorts of 42 tickets** on the same seven-worker ring as v3.6. They open in rounds 1, 33 and 65. Each cohort includes all ordered source–reader pairs. Twelve new assignments use seeds 3700–3735 grouped in consecutive triples. Reuse each assignment across all settings. Each worker has an urgent and a routine ticket at each distance per cohort. The first arrival pattern uses six waves two rounds apart in each cohort. The second uses gaps of five, zero and five, so the middle cohort arrives at once.
- Every case offers **4,608 bytes through round 96**. The three 32-round blocks supply 48/48/48, 24/48/72, 72/48/24 or 60/24/60 bytes per round. A fifth profile alternates 24 and 72 every four rounds. From round 97 onward every profile supplies 48 bytes per round until all receipts arrive. Include the drain in deadline and waiting scores. Report unfinished tickets at round 96 separately.
- Reuse one-round admission, 12-byte updates, six-byte receipts, solo hop counts, the five-round urgent wait allowance and 22-round routine allowance. At most one hop per ticket per round. Transmit in rank order, stopping when the next hop does not fit. Do not skip it. Break ties by time the hop became ready and then input order. All policies carry all late work to completion. The scheduler sees released tickets, past service and current capacity only. Every ticket is independent. The controller knows remaining sizes and routes exactly.
- **Primary setting** is the middle burst with a 60/24/60 capacity dip. Compare the automatic rule with a 12-round aging threshold against earliest deadline, the automatic rule without aging, and the two fixed rules that prioritize reachable deadlines. Also show every combination of timing and capacity. Do not use the most favorable setting as the headline.

## Frozen policies

For round t, slack is deadline minus t plus one minus remaining hops. A negative value proves this ticket will miss its deadline even if served in every remaining round. Nonnegative slack does not guarantee success when other tickets compete.

1. Earliest absolute deadline, fewest bytes left and least slack are three fixed controls. They include all tickets in their ranking.
2. Two more controls put tickets with nonnegative slack first. They rank that group by earliest deadline or fewest remaining bytes. The second group is served by earliest deadline.
3. **Automatic** uses the same two groups. At each round, sort the first group by deadline. If work through any deadline exceeds current capacity times the inclusive rounds to that deadline, choose fewest remaining bytes for this round. Otherwise choose earliest deadline. Ignore future arrivals and assume today's capacity for this test. This pressure signal is a heuristic, not a proof of schedulability.
4. **Aging** uses automatic ranking, but first gives one hop to the longest continuously waiting ready ticket if it has waited at least 6, 12 or 24 complete rounds. This resets that ticket's wait. A threshold is a promotion trigger, not a maximum wait guarantee.
5. **Overdue lane** uses automatic ranking, but gives the first hop in every fourth round to the longest waiting ticket past its absolute deadline, if any. All variants calculate pressure before any promotion. A promotion counts even when the chosen ticket would have won anyway.

## Outcomes

Count on-time receipts out of 1,512 per setting, urgent and routine separately. Report matched gains and losses against earliest deadline, automatic and the stronger of the two fixed reachable-first rules by aggregate deadline count, favoring earliest deadline on ties. This last reference is a retrospective diagnostic and never controls dispatch. Record each ticket's longest continuous gap with no progress, including the wait for its first hop. Report the number with a gap **over 12**, worst gap, nearest-rank P95 flow time, P95 slowdown relative to solo service, P95 and maximum tardiness among missed tickets, total tardiness, phase-boundary backlog and drain time. A long gap is a starvation warning. Finite draining workloads cannot prove absence of starvation on open-ended traffic.

The host evaluator compares primary runs using actual transmitted hops as turns. Flag lost passes and extra turns at equal or better score. The prior study used a different set of arrivals. Verify the fixed controls against its original traces separately.

[Urgency](https://arxiv.org/abs/2612.33869) motivates separating recoverable deadlines and aging. [CONDUCTOR](https://arxiv.org/abs/2612.27277) motivates re-evaluation during execution. [Cascade](https://arxiv.org/abs/2608.06557) motivates tracking slack. [Liu et al.](https://arxiv.org/abs/2606.09061) study age-aware scheduling. [Yuan et al.](https://arxiv.org/abs/2604.06970) separate priority ordering from overload control. Our simple rules do not reproduce those systems.

## What happened

The [frozen design](https://github.com/dmoliveira/agent-swarm-atlas/tree/0cace07/bench) precedes scoring. [Compare the ten policies](https://dmoliveira.github.io/agent-swarm-atlas/dispatch.html#compare) or [download every result](../docs/dispatch/summary.csv).

### When the burst and the capacity dip coincide

The channel offers 60 bytes per round, falls to 24 at round 33, then returns to 60 at round 65. Each policy serves 1,512 tickets across twelve assignments, including 756 per urgency class. “Long waits” counts tickets with at least one continuous pause over 12 rounds. Total lateness sums rounds past the deadline across all tickets. The denominators stay fixed even when a policy defers work.

| Policy | On time | Urgent | Routine | Long waits | Worst pause | P95 flow | Total lateness |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Earliest due | 906 | 436 | 470 | 613 | 40 | 45 | 6,689 |
| Shortest | 1,036 | 461 | 575 | 517 | 60 | 54 | 9,871 |
| Least slack | 831 | 351 | 480 | 523 | 36 | 45 | 9,174 |
| Reachable due | 1,272 | 600 | 672 | 324 | 68 | 72 | 10,298 |
| Reachable short | 1,214 | 544 | 670 | 356 | 71 | 75 | 12,888 |
| Automatic | 1,222 | 548 | 674 | 351 | 70 | 75 | 12,861 |
| Age 6 | 1,173 | 548 | 625 | 372 | 36 | 75 | 16,752 |
| Age 12 | 1,187 | 548 | 639 | 358 | 37 | 75 | 16,281 |
| Age 24 | 1,222 | 548 | 674 | 351 | 43 | 76 | 15,022 |
| Overdue lane | 1,210 | 548 | 662 | 354 | 67 | 74 | 13,278 |

**Separating unreachable deadlines helped.** Moving tickets with negative slack behind the rest and keeping deadline order within each group (Reachable due) recovered 366 timely receipts against ordinary earliest deadline and lost none. The worst pause rose from 40 to 68 rounds and total lateness rose from 6,689 to 10,298 rounds. This trade matters when an overdue response still has value.

**Switching did not improve deadline counts.** Automatic gained three and lost 53 against Reachable due. It met 1,222 deadlines against 1,272. It beat the other fixed option, Reachable short, by eight. It switched to size ordering for 276 rounds and used deadline order for 822. Remaining rounds had no reachable ticket or no active work. The controller projects the current rate forward. It cannot see the recovery in supply at round 65. Its overload test does not prove that size ordering is the right response.

**The 12-round promotion rule helped the worst wait but hurt completions.** Against Automatic it reduced the maximum pause from 70 to 37 rounds. It lost 35 routine deadlines and recovered none. Against ordinary earliest deadline it gained 321 and lost 40. Against Reachable due it lost 85 and gained none. The [matched checks](../docs/dispatch/efficiency.json) flag lost wins even when total successes increase. None of these schedules needed more hops. Each sent 6,048 hops across the twelve assignments.

**An overdue slot had little effect on extreme pauses.** Reserving the first hop every fourth round for already overdue work when present (214 promotions) reduced the worst pause from 70 to 67. It lost 12 deadlines versus Automatic. Waiting for a 24-round age trigger instead preserved all 1,222 wins, reduced the worst pause to 43 but added 2,161 rounds of total lateness. The promotion count includes cases where the same ticket might otherwise have gone first.

### Two handoffs that explain the aggregates

- [Assignment 2, G → D](https://dmoliveira.github.io/agent-swarm-atlas/dispatch.html?batch=2&ticket=GD&round=56#trace) became ready at round 33. Automatic did not send its first hop until round 103. Age 12 brought that hop forward to round 56, cutting the longest pause from 70 to 23. The final receipt moved from round 109 to 107. Both missed the round 60 deadline.
- [Assignment 1, B → D](https://dmoliveira.github.io/agent-swarm-atlas/dispatch.html#trace) was due at round 58. Automatic transmitted its four hops in rounds 50–53. Age 12 sent them in rounds 54, 76, 100 and 105. Progress on other waiting tickets coincided with a 47-round miss on this one.

### Sensitivity to supply and arrivals

All profiles offer the same 4,608 bytes through round 96. Each run needs 4,536 bytes of actual service, but unused supply cannot be carried forward. Late service after round 96 is charged at the same 48-byte rate. A paired gain means Automatic succeeded where Reachable due failed. A paired loss is the reverse.

| Arrivals | Supply | Reachable due | Reachable short | Automatic | Gained / lost | Age 12 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Burst | Dip | 1,272 | 1,214 | 1,222 | 3 / 53 | 1,187 |
| Burst | Flat | 1,427 | 1,289 | 1,343 | 1 / 85 | 1,341 |
| Burst | Rising | 1,211 | 1,158 | 1,185 | 72 / 98 | 1,091 |
| Burst | Falling | 1,346 | 1,208 | 1,240 | 19 / 125 | 1,201 |
| Burst | Pulse | 1,397 | 1,242 | 1,332 | 12 / 77 | 1,325 |
| Waves | Dip | 1,315 | 1,132 | 1,302 | 53 / 66 | 1,231 |
| Waves | Flat | 1,466 | 1,233 | 1,464 | 0 / 2 | 1,436 |
| Waves | Rising | 1,290 | 1,135 | 1,284 | 58 / 64 | 1,144 |
| Waves | Falling | 1,301 | 1,151 | 1,281 | 49 / 69 | 1,226 |
| Waves | Pulse | 1,431 | 1,206 | 1,346 | 11 / 96 | 1,323 |

Automatic trailed Reachable due by two to 106 tickets across these ten paired conditions. The same twelve assignments are repeated. Treat the range as sensitivity to these fixtures. The next comparison should hold out new arrival traces, perturb estimates of remaining service and model the cost of switching. Measure both progress and residual value after a missed deadline.

## Replay without inference

Run from the repository root with Python 3.12. The main study requires only the standard library.

```sh
python3 tests/check_dispatch.py
python3 bench/dispatch_report.py
# Optional host comparison
python3 bench/dispatch_report.py --tool /path/to/evaluate_efficiency.py
```

- [Inputs](../docs/dispatch/protocol.json) contain the three cohorts for each assignment. Ticket index 0–125 points to a position in the concatenation of that assignment's three consecutive batches. Each ticket's route determines its number of outbound and return hops.
- [Traces](../docs/dispatch/traces.json) are keyed by arrivals, capacity and policy. A log stores ordered ticket indices served each round, one mode character per round, and the one-based promotion rounds. D denotes deadlines, S shortest remaining bytes, L least slack, R only unreachable deadlines left in the current round, and a dash idle. The first ticket of a promotion round gets that protected hop.
- [Summary](../docs/dispatch/summary.csv) uses nearest-rank percentiles. Flow includes both release and receipt rounds. Tardiness counts rounds beyond the deadline, with P95 restricted to misses. Backlog includes all released unfinished tickets at each boundary. Drain sums the extra rounds needed beyond round 96 across assignments.
- [Verification](../tests/check_dispatch.py) reconstructs pressure from due-date buckets, checks every transmitted prefix and reconciles waits, deadlines, backlog and total traffic. It also changes future capacity and removes future arrivals to check that early decisions are unaffected, and compares the old fixed controls against 216 v3.6 schedules.
