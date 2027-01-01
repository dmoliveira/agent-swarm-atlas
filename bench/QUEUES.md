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
