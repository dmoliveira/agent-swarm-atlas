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
