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
