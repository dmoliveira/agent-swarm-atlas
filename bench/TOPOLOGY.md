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

## Results and limits

The [design commit](https://github.com/dmoliveira/agent-swarm-atlas/tree/b1ff650/bench) precedes scoring. The primary comparison below has one worker offline and a three-round deadline. Every row covers the same 210 cases. “Others” sums per-case counts of distinct workers receiving revision 2 beyond the author and intended reader. “Extra” counts cases using more active rounds at equal or better delivery than star flooding.

| Policy | Delivered | Messages | Others | Gains / losses | Extra |
| --- | ---: | ---: | ---: | ---: | ---: |
| Star flood | 180 | 960 | 600 | 0 / 0 | 0 |
| Tree flood | 140 | 668 | 408 | 12 / 52 | 72 |
| Ring flood | 168 | 742 | 448 | 24 / 36 | 72 |
| Mesh flood | 210 | 1,260 | 840 | 30 / 0 | 0 |
| Star fixed | 180 | 330 | 120 | 0 / 0 | 0 |
| Tree fixed | 140 | 378 | 184 | 12 / 52 | 72 |
| Ring fixed | 168 | 364 | 154 | 24 / 36 | 68 |
| Mesh fixed | 210 | 210 | 0 | 30 / 0 | 0 |
| Board open | 210 | 1,470 | 840 | 30 / 0 | 90 |
| Board scoped | 210 | 420 | 0 | 30 / 0 | 90 |

### Follow a single update

[Start at A, send to C with B offline](https://dmoliveira.github.io/agent-swarm-atlas/topology.html?policy=ring-flood&trial=ACB&rounds=3#lab). A sends to B and G. Only G receives the update. F and then E receive it by the deadline. Give the same graph two more rounds and D relays to C. Fixed routing tries only B. Under this failure model the ring becomes a six-worker chain, so the longest successful path needs five rounds.

| Round | Fixed ring | Flood ring | Flood star |
| --- | ---: | ---: | ---: |
| 1 | 70 | 70 | 60 |
| 2 | 126 | 126 | 180 |
| 3 | 168 | 168 | 180 |
| 4 | 168 | 196 | 180 |
| 5 | 168 | 210 | 180 |
| 6 | 168 | 210 | 180 |

The alternate path becomes useful only after round three. At five rounds, ring flooding costs 798 transmissions versus 364 on the fixed ring, recovering 42 cases. No star path survives an unavailable central relay between leaves. There are 30 such ordered pairs. On a direct mesh every recipient is a neighbor by construction. A mesh has 21 links versus seven on a ring and six on a tree or star. Neither link provisioning nor the time to discover a route is priced here.

### Storage can reverse the outcome

Open and scoped delivery both depend on the dedicated board. With S unavailable, each policy loses all 42 handoffs. With one worker unavailable instead, targeting notifications eliminates 840 other-reader events and saves 1,050 transmissions including 210 dropped notifications. It assumes the service already knows the subscriber.

When the stale cache writes immediately after round two, all board deliveries have already arrived and all are overwritten under arrival order. On ring flooding, 126 of the 168 delivered updates are overwritten. The 42 arrivals in round three regain the correct value. The version guard retains all 168 deliveries. A slower path can look better under arrival order solely because of timing. This is an adversarial ordering example, not an estimated frequency. The next test should vary detection time and compare rerouting after a missed acknowledgement with always sending on both paths.

## Reproduction

Use Python 3.12 from the repository root. No third-party dependencies or inference services are required.

```sh
python3 tests/check_topology.py
python3 bench/topology_report.py
# Optional host comparison
python3 bench/topology_report.py --tool /path/to/evaluate_efficiency.py
```

- [Protocol](../docs/topology/protocol.json) and [trace file](../docs/topology/traces.json) store 2,604 paths. Case keys encode source, reader and offline node, with a dash for all online. Each nested batch contains two-letter directed transmissions. The summary evaluates prefixes at six deadlines, so rows reuse paths.
- [CSV](../docs/topology/summary.csv) contains 132 rows. Last and guard columns give readers retaining revision 2 after an old revision at the indicated round. The 12 board outage rows use the open board as baseline.
- [Paired checks](../docs/topology/efficiency.json) treat an active transmission batch as a turn. A turn-count flag can accompany better delivery. Zero tokens reflects simulation. For example, both boards improve delivery by 30 cases and use more rounds in 90 cases at equal or better delivery.
- [Checks](../tests/check_topology.py) independently compute surviving distances with Floyd–Warshall, verify each sender already had the update, enforce that fixed routes follow their original plan and check both memory policies against event order.
