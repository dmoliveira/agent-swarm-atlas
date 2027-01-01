# Shared capacity and backpressure · design before scoring

## Research question

When seven agents share a communication budget, can controlling admission to an ordered queue improve deadlines without pushing delays onto routine work? Compare matched schedules under equal arrivals, payload sizes and routes. This deterministic experiment isolates contention. It does not run LLMs, model a GPU or simulate a real network.

## Workload

Reuse the [v3.5](RECOVERY.md) healthy seven-worker ring, single shortest route, full 12-byte tuple and six-byte acknowledgement. Each of the 42 ordered source–destination pairs has its own independent ticket identity supplied by the simulator. Ignore headers. Each ticket takes one round per hop out and back in isolation. The reader sends the receipt starting the round after delivery. A ticket finishes only when the receipt reaches its author. Disable failures and retries. No individual byte cap applies.

Twelve fixed seeds give different assignments and tie orders. Every sender has one urgent and one routine ticket at each distance (one, two or three hops). Shuffle the six tickets per sender and release one per wave. Shuffle tie order independently. Use the same assignments for simultaneous arrivals, two rounds between waves and eight rounds between waves. All have 21 urgent and 21 routine tickets. Each deadline includes isolated service plus five waiting rounds for urgent tickets or 22 for routine. End-of-round completion at the deadline counts. These are chosen stress cases, not measured demand.

## Policies and admission

Each ticket has one eligible hop at a time. At the start of each round, a controller admits ready hops into an ordered downstream queue until the next hop would exceed its limit. The limit is one round of bytes, two rounds or unbounded (eager). It includes any existing queue. Admitted hops cannot be reordered. The server then transmits a FIFO prefix fitting 24, 48 or 96 bytes. Do not skip a head packet to fill the remainder. Unused capacity expires. There is no link-specific limit. All tickets drain even if late. Count waiting before admission and in the downstream queue.

- **FIFO** picks the hop ready longest, then fixed tie order. **Urgent** places urgent work first. **Deadline** uses earliest absolute ticket deadline. **Shortest** uses fewest remaining bytes, including the receipt. All break ties by FIFO.
- **Rotate** scans cyclically through ticket authors, taking the oldest ready hop per author, continuing from the last admission across rounds. Start at A.
- **Receipt reserve** applies earliest deadline, but first admits ACKs while queued ACK bytes are below 25%, 50% or 100% of one round of capacity. Fall back to the earliest deadline among all work when the target is reached or no receipt is waiting. Recompute on each admission. These are priority targets, never dedicated idle slots. The zero-share control is Deadline.

## Frozen comparisons

Primary setting uses waves two rounds apart and 48 bytes per round. Compare the eight policies and three admission limits against eager FIFO on exactly 504 tickets, split evenly by urgency. Separately compare each one-round limit against the same policy with eager admission. Sweep all nine workload and capacity combinations. Do not select the best seed. Report on-time counts by class, matched gains and losses, nearest-rank p95 flow time, p95 slowdown relative to solo service, worst sender on-time rate, upstream and queue waits, byte utilization and peak queued bytes. Each seed reuses the same paths. Observations are dependent. The primary host comparison scores the ticket deadline and uses actual transmitted hops as turns. Idle waiting is reported separately. Flag extra turns at equal or better outcome, including failure ties.

[Feng et al.](https://arxiv.org/abs/2609.10964) motivate release limits. [Lee et al.](https://arxiv.org/abs/2611.23558) motivate slowdown. [HEAR](https://arxiv.org/abs/2610.06597) motivates using both queue state and workflow intent. [Maestro](https://arxiv.org/abs/2606.12950) motivates separate priority classes. [MCPP](https://arxiv.org/abs/2605.06110) motivates scoring completion under a budget. The simulator implements simple scheduling rules, not those systems.

## Results

The [design commit](https://github.com/dmoliveira/agent-swarm-atlas/tree/6352676/bench) precedes scoring. Use the [interactive lab](https://dmoliveira.github.io/agent-swarm-atlas/queues.html) to inspect the full grid or [download 216 rows](../docs/queues/summary.csv).

### Two rounds between waves, 48 bytes per round

Each policy drains the same 504 tickets, 252 per class. The queue limit is expressed in rounds of capacity. A one-round queue holds at most 48 bytes here. All counts refer to the return of a receipt by the ticket deadline.

| Policy | Limit | On time | Urgent | Routine | Gains / losses vs eager FIFO | P95 rounds | P95 slowdown | Lowest sender / 72 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| FIFO | Eager | 277 | 31 | 246 | 0 / 0 | 28 | 7× | 37 |
| FIFO | 1 | 277 | 31 | 246 | 0 / 0 | 28 | 7× | 37 |
| Earliest deadline | Eager | 283 | 41 | 242 | 11 / 5 | 28 | 7× | 39 |
| Earliest deadline | 2 | 411 | 163 | 248 | 136 / 2 | 26 | 8× | 57 |
| Earliest deadline | 1 | 495 | 245 | 250 | 220 / 2 | 26 | 9× | 69 |
| Urgent first | 1 | 399 | 213 | 186 | 182 / 60 | 30 | 10× | 55 |
| Shortest remaining | 1 | 401 | 149 | 252 | 124 / 0 | 26 | 4.33× | 56 |
| Rotate authors | 1 | 270 | 33 | 237 | 5 / 12 | 29 | 7.5× | 34 |
| 25% receipt target | 1 | 495 | 245 | 250 | 220 / 2 | 27 | 9× | 69 |
| 50% receipt target | 1 | 489 | 239 | 250 | 214 / 2 | 27 | 9× | 67 |
| 100% receipt target | 1 | 490 | 240 | 250 | 215 / 2 | 27 | 9× | 67 |

**What admission changed.** Shortening the FIFO queue to one round dropped its peak from 420 bytes to 48 bytes but moved 7,458 waiting rounds from inside to outside the queue. The service order stayed fixed. Earliest deadline could use the same limit to reconsider which ticket to admit every round. Against eager admission with the same rule, it gained 213 and lost one, rising from 283/504 to 495/504. Total waiting fell from 7,223 to 4,739 rounds. Utilization fell from 94.5% to 86.5%. A full channel and timely receipts are different objectives.

**Who lost.** Versus eager FIFO, the one-round deadline policy gained 220 tickets and lost two. The [paired evaluator](../docs/queues/efficiency.json) flags even a single lost pass as a regression. All policies use 2,016 transmitted hops across the twelve assignments, so no extra-turn flags arose. Two examples are [A → D in assignment 2](https://dmoliveira.github.io/agent-swarm-atlas/queues.html?batch=2&ticket=AD#inspect) and [E → B in assignment 5](https://dmoliveira.github.io/agent-swarm-atlas/queues.html?batch=5&ticket=EB#inspect). The former returned at round 34 against a deadline of 32, the latter at 35 against 34. Both were routine. The [B → F urgent ticket](https://dmoliveira.github.io/agent-swarm-atlas/queues.html?batch=1&ticket=BF#inspect) improved from round 28 to 11, meeting its round 13 deadline.

**How to read the tail.** The 95th percentile of completion time fell from 28 to 26 rounds against eager FIFO, but P95 slowdown rose from 7× to 9×. Slowdown uses each ticket’s own hop count as the denominator before taking the percentile. A short trip can have a large slowdown while still meeting a long routine deadline. The lowest sender score sums on-time receipts for each author across all assignments, then takes the minimum. It does not measure the worst individual wait.

### Changing the load

| Wave gap | Bytes per round | FIFO eager | Deadline, limit 1 | Shortest, limit 2 |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 24 | 16 | 84 | 183 |
| 0 | 48 | 101 | 336 | 298 |
| 0 | 96 | 282 | 504 | 375 |
| 2 | 24 | 41 | 86 | 256 |
| 2 | 48 | 277 | 495 | 371 |
| 2 | 96 | 483 | 504 | 498 |
| 8 | 24 | 193 | 299 | 348 |
| 8 | 48 | 504 | 504 | 504 |
| 8 | 96 | 504 | 504 | 504 |

At [24 bytes with two rounds between waves](https://dmoliveira.github.io/agent-swarm-atlas/queues.html?budget=24&policy=shortest&window=2#matrixLab), one-round earliest deadline delivers 85 urgent and one routine ticket on time. Shortest with two rounds delivers 89 urgent and 167 routine on time. Overdue tickets keep competing until they finish, which can crowd out work that still has time. A useful next experiment is to compare continuing overdue work with a separate recovery queue while retaining a minimum service rate for routine work.

## Reproduce and audit

Run from the repository root with Python 3.12. The core experiment needs no dependencies or network access.

```sh
python3 tests/check_queues.py
python3 bench/queues_report.py
# Optional comparison with the same host evaluator as previous releases
python3 bench/queues_report.py --tool /path/to/evaluate_efficiency.py
```

The [input file](../docs/queues/protocol.json) records the assignment order and ticket symbols. The [trace file](../docs/queues/traces.json) indexes logs by gap, budget, policy and limit (0 means eager). Each array contains twelve assignment strings. A space separates rounds and a colon separates the ordered list of newly admitted symbols from those transmitted that round. Each symbol identifies the same ticket throughout a run. For an outbound distance of d, its first d sends carry updates and its last d sends carry receipts.

The [independent checks](../tests/check_queues.py) replay the logs to verify releases, FIFO service, byte constraints, waiting time conservation, final outcomes and peak depth. Percentiles use nearest rank over all 504 tickets. Queue peak is sampled after admission and before service. Utilization divides total bytes by capacity times total elapsed rounds, including idle time. Tickets in a schedule compete, and assignments reuse routes. Scores describe these fixtures and chosen deadlines, not independent population estimates.
