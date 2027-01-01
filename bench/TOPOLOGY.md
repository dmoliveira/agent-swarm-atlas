# Communication and memory · frozen design

## Question

Can a single new fact reach the right worker before a deadline? What does a redundant path cost, and can a delayed cache overwrite a good delivery? This is an exhaustive, deterministic protocol simulation. No model calls or real network timings are involved. The purpose is to isolate transport from reasoning.

## Matched cases

Seven workers A–G share a ticket. One originates revision 2. A different worker needs that revision to proceed. Every ordered pair appears once with all workers up (42 cases) and once for each possible unavailable third worker (210 cases). An unavailable worker cannot receive or relay, even if the graph could use it. The source and destination are always up. One simultaneous batch traverses one link per round. Use **three rounds** as the primary deadline, sweep one through six. No probability distribution over outages is assumed. Report healthy and outage results separately.

## Communication policies

- Star centered on A, binary tree with A above B and C, ring A–G in alphabetical order and complete mesh. Edges go both ways. Compare identical graphs under two rules. **Flood** forwards once at first receipt, excluding the incoming sender. Agents have no global seen set. Count duplicate transmissions and attempts to the offline worker. Use alphabetic sender order for simultaneous ties. **Direct route** uses one shortest path chosen on the intact graph with alphabetic tie breaking. It has no outage oracle or automatic replan. Paths are precomputed without charging a discovery cost.
- **Open board** and **scoped board** use an additional service S. Charge one write in round 1, then one notification per subscribed worker in round 2, excluding the author. Open subscribes all other workers. Scoped subscribes the intended reader alone. No queue delay or storage cost. Repeat all 42 healthy board cases with S unavailable as a separate stress test. This dedicated service makes boards architecturally different from a worker hub.
- Finish counting at the end of the first successful batch or the deadline, whichever comes first. Count every attempted link transmission in those batches, including drops. No stop signal is simulated. Count distinct other workers receiving the fact through that point, excluding the author, intended reader and service. This measures exposure, even when the other worker is a necessary relay. It does not measure a privacy breach.
- Record matched gains and losses against star flooding, attempted transmissions, exposure, and extra active rounds at equal or better delivery, including failure ties. Use the host evaluator on the primary deadline with active rounds as turns and zero model tokens. Inactive waits cost no turns.

## Memory test

Score the very same delivery paths with a stale local revision 1 reappearing at the reader after the round 2 network batch, independent of transport. Also sweep stale arrivals after rounds 1 and 3. Evaluate at the chosen deadline, including cache events after transport finishes. **Last arrival wins** replaces the current value with the most recent arrival. **Version guard** retains the highest revision. Count regressions among delivered cases separately from unreachable or late deliveries. The guard assumes truthful, comparable versions from a single writer. It cannot recover a missing update or resolve concurrent writers.

## Research context

[DecArena](https://arxiv.org/abs/2611.15521) studies discovery under graph constraints. [When Messages Go Wrong](https://arxiv.org/abs/2610.15459) motivates alternate paths under failure. [CoMemBench](https://arxiv.org/abs/2609.32192) motivates counting collateral sharing. [BusMA](https://arxiv.org/abs/2609.15054) and the [blackboard study](https://arxiv.org/abs/2507.01701) motivate shared state. Our one-fact rules omit language, semantic corruption, subscriptions learned by agents and adaptive decisions. They do not reproduce those experiments.
