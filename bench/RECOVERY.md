# Rerouting under a byte budget · pre-scoring protocol

## Scope and cases

Start with the seven-worker ring from [v3.4](TOPOLOGY.md). Replay its 42 ordered healthy pairs and 210 single-relay outages. Add a separate 42-case scenario with all workers online and a dropped first receipt. Each case starts fresh. The author and reader stay online. Score at 6, 10 and 14 rounds with 64, 128, 256, 512 and 1,024 application bytes shared across both paths and both directions. Primary comparison uses **128 bytes, 10 rounds, one offline worker**, with the lossless tuple as the primary format. Check the three- and five-round delivery numbers against v3.4 separately with a nonbinding budget. Do not pool scenarios or interpret their frequencies as production probabilities.

## Transport

A round moves one packet one hop. The primary route is the shorter arc. One backup may travel along the opposite arc. No sender can see relay status. The four schedules are primary only, both directions immediately, a hedge after two rounds without a receipt, and a timeout after twice the primary distance without a receipt. A receipt arriving at the end of the wait suppresses the backup. In-flight packets keep moving and incur charges even after success. No cancellation is assumed.

Every complete data arrival schedules an acknowledgement (ACK) on the reverse path starting in the next round. In the receipt-loss scenario, drop just the first ACK on its first hop. Charge every attempted hop even on a drop. If the remaining allowance cannot cover a whole packet, block that packet without charging or retrying it. Within a round, process ACKs before data and primary before backup within each class. The same reader may acknowledge both arrivals but applies a given ticket and revision only once. This assumes shared route knowledge, deterministic timing, a central byte meter, no queuing, and no cost for headers, schema distribution, or deduplication storage.

## Message utility

Run three stock allocation examples for every transport case. Each has ticket 42, revision 2, eight units on hand, six requested and either 0, 2 or 4 reserved. The worker should allocate the lesser of the request and the unreserved units. Use three UTF-8 JSON representations without whitespace. A named record transmits all five fields. A tuple transmits the same fields in the agreed order. A lossy tuple omits the reserved count and its reader assumes zero. Its failure case is intentional. The ACK carries the ticket and revision. ASCII single-digit values make lengths constant across inventory variants, so all three variants can share a transport trace. Report physical metrics per transport case and action metrics over three allocations per case.

## Outcomes and checks

Report deliveries, duplicates, ACKs, correct allocations, incorrect allocations, **correct allocations with a receipt**, bytes, blocked packets and active rounds. Use the host efficiency evaluator on matched confirmed allocations at the primary setting against primary-only tuple, counting rounds with at least one attempted transmission as turns. Flag extra turns at equal or better outcome including failure ties. A simulation uses no model tokens. A receipt means arrival only. It cannot validate an allocation. No measured network latency, real cost or model quality is inferred.

[When Messages Go Wrong](https://arxiv.org/abs/2610.15459) motivates the backup path. [The Tail at Scale](https://research.google/pubs/the-tail-at-scale/) motivates delayed duplication. [RFC 7252](https://www.rfc-editor.org/rfc/rfc7252.html#section-4.2) distinguishes acknowledgement from application response. [Xie et al.](https://arxiv.org/abs/2610.03769) motivate measuring receiver decisions. The rules are an illustrative model, not a protocol implementation or paper replication.

## Findings

The [protocol commit](https://github.com/dmoliveira/agent-swarm-atlas/tree/ae128f6/bench) precedes scoring. [Open the retry lab](https://dmoliveira.github.io/agent-swarm-atlas/recovery.html) or download the [full table](../docs/recovery/summary.csv).

### Matched comparison

Each row below uses the 12-byte full tuple, one worker offline, a 128-byte allowance **per handoff** and ten rounds. There are 210 transport cases and 630 allocation tests. Bytes sum across 210 cases. Extra rounds counts allocation tests where more active rounds yielded an equal or better binary result against single-path transmission. A failure tie is included.

| Backup | Delivered | Receipt returned | Bytes | Correct with receipt | Tests using extra rounds |
| --- | ---: | ---: | ---: | ---: | ---: |
| None | 168 | 168 | 6,216 | 504 | 0 |
| Both immediately | 210 | 210 | 14,700 | 630 | 252 |
| Wait two rounds | 210 | 196 | 12,012 | 588 | 210 |
| Wait for timeout | 210 | 168 | 8,484 | 504 | 126 |

**The deadline changes the decision.** At six rounds, none of the backup policies beats the single path on confirmed allocations, even though the immediate backup delivers all 210 updates. At ten rounds, the immediate backup recovers all 42 missing receipts versus the single path. At fourteen rounds, timeout and immediate backup both collect 210 receipts. Timeout then uses 9,492 bytes, 35.4% less than the immediate policy. These rules favor immediate duplication under a tight deadline and waiting when the full return journey fits. The [paired evaluator](../docs/recovery/efficiency.json) flags the added rounds for all three backup schedules at the primary settings.

**Why a backup takes fourteen rounds.** For A to C with B down, the first hop fails. A waits four rounds for a two-hop trip out and back. The five-hop backup starts in round five, reaches C in round nine and returns to A in round fourteen. In general the two arc lengths sum to seven, so waiting for twice the short distance then taking the long path out and back always uses fourteen rounds in this model. [Inspect the last receipt](https://dmoliveira.github.io/agent-swarm-atlas/recovery.html?deadline=14&round=14#lab).

**A tight cap can reverse the result.** At [64 bytes and ten rounds](https://dmoliveira.github.io/agent-swarm-atlas/recovery.html?cap=64&policy=parallel#comparison), immediate replication delivers 182 full tuples against 168 with a single path. But it returns only 126 receipts versus 168. Sending an extra copy can consume the bytes needed for the response. This comparison uses a single shared allowance, including unsuccessful sends. The next experiment should reserve a return budget before authorizing the backup.

**Receipt loss is different from relay failure.** Dropping the first ACK with all workers online leaves all 42 initial deliveries intact. At fourteen rounds and 128 bytes each backup schedule obtains all 42 receipts and produces 42 duplicate deliveries. Without a backup there are no receipts. Applying the same ticket and revision only once is an explicit assumption of the reader.

### Lossless packing and a deliberately lossy shortcut

Named fields cost 67 bytes per data hop. Removing repeated field names using a shared tuple schema reduces this to 12 bytes, with all five values preserved. Sending both ways at the primary setting yields 70 deliveries for the named record and 210 for the tuple. A 512-byte cap lets both formats reach all 210. The byte advantage relies on the receiver already knowing the schema and on this particular short record.

Omitting reserves saves another two bytes. The resulting ten-byte tuple gets all 210 receipts under immediate duplication, but yields only 420 correct allocations across 630 tests. For four reserved units the reader hands out six when only four are available. This designed counterexample demonstrates why transport and application correctness need separate measures. It does not estimate the failure rate of a learned compressor.

### Reproduction

Run with Python 3.12 from the repository root. The regular checks need no external services or models.

```sh
python3 tests/check_recovery.py
python3 bench/recovery_report.py
# Optional paired comparison using the host evaluator
python3 bench/recovery_report.py --tool /path/to/evaluate_efficiency.py
```

The [protocol](../docs/recovery/protocol.json) fixes the case order, formats, payloads and settings. In [traces.json](../docs/recovery/traces.json), use the scenario, cap, format and schedule as a slash-separated index key. The case position selects a reference into the shared event list. Events store round, route, packet type, directed hop, status and charged bytes. The trace includes all fourteen rounds that have events. Scoring takes a prefix, so a dimmed hop in the lab does not count before its round. The 17,640 transport runs give 540 aggregate rows across the three deadlines. Stock variants reuse the same trace because packet lengths are identical across variants.

[Checks](../tests/check_recovery.py) derive directions and hop offsets independently with modular distances, replay every charge and loss, verify timeout behavior, and compare unbounded three- and five-round delivery against v3.4. The CSV column `verified` counts correct allocations with an ACK. `extra_turn_trials` is populated only for the primary comparison. Active rounds have at least one charged hop. The evaluator multiplies those rounds across the three stock examples. It marks regressions for added turns or lost correct outcomes. It does not measure byte efficiency or simulated idle time.
