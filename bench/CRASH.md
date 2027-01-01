# When the worker exits between two commits

## Design before capture

How do simultaneous deliveries and a real process exit change the lost-receipt result? The [previous study](RECEIPTS.md) used sequential A2A messages and cleared a cache. This test isolates the storage boundary in Python. It uses two independent temporary SQLite databases. The sender records a ticket's state and the receiver appends an effect row. No shared transaction, model, network or external write participates.

Each trial starts with an empty ticket namespace. Release 1, 2, 4 or 8 worker threads for the **same logical operation**. Each has separate connections. All read the initial sender state before any thread may proceed. A second barrier separates local decisions from delivery. Wait for all deliveries before marking the ticket done. This deliberately forces a conflicting interleaving. SQLite serializes its writes.

1. **Check then send** reads for completion before sending. No reservation. Reference policy.
2. **Claim once** inserts a unique local claim. Only the winner sends. Redelivery skips an existing claim even without confirmation.
3. **Pending** inserts one pending ticket. Only the winner sends. Recovery resends pending work.
4. **Receiver key** uses the first policy plus a unique operation key stored with the effect. Each caller gets the stored receipt.
5. **Pending + key** combines the pending ticket with the same receiver rule.

Run a clean control and three deliberate child process exits, after the sender decision, after receiver commits and after the sender records completion. Each exit uses a distinct code and bypasses normal cleanup. Redeliver the same ticket once after each exit in the surviving parent with fresh connections. Never resend a confirmed ticket. Keep the initial snapshot, recovery and final state. Rotate the five policies across five repetitions for each of sixteen schedules. Elapsed time does not enter the primary score. Record elapsed wall time including worker launch and recovery for diagnostics only.

Success requires one committed effect with the correct ticket and a confirmed sender record. Separately report no effect, duplicate tickets, excess rows, missing confirmations and sends. Match schedules by fan-out, exit and repetition. Count one initial dispatch per ticket plus one turn for each delivery attempt, including a receiver returning its saved answer. The common dispatch keeps zero-send cases valid for the host evaluator and cancels in differences. Flag extra turns at equal or better binary outcome against Check then send and compare the two keyed policies. A skipped operation uses zero sends. The equally weighted cases are designed stress tests, not deployment rates.

## Measured outcomes

[Replay a trial](https://dmoliveira.github.io/agent-swarm-atlas/crash.html) · [Filter all results](https://dmoliveira.github.io/agent-swarm-atlas/crash.html#results) · [Design before scoring](https://github.com/dmoliveira/agent-swarm-atlas/tree/04a0152/bench) · [Raw events](../docs/crash/trials.json) · [Scores](../docs/crash/scores.csv)

| Policy | Confirmed once | No effect | Duplicate tickets | Excess rows | Unconfirmed | Sends |
|---|---:|---:|---:|---:|---:|---:|
| Check then send | 30 / 80 | 0 | 50 | 185 | 0 | 265 |
| Claim once | 40 / 80 | 20 | 0 | 0 | 40 | 60 |
| Pending | 60 / 80 | 0 | 20 | 20 | 0 | 100 |
| Receiver key | 80 / 80 | 0 | 0 | 0 | 0 | 265 |
| Pending + key | 80 / 80 | 0 | 0 | 0 | 0 | 100 |

One logical ticket can generate many extra writes. In the [eight-worker race without an exit](https://dmoliveira.github.io/agent-swarm-atlas/crash.html?width=8&rule=check&cut=clean#replay) each thread wrote one row. The sender recorded success. That is one duplicate ticket and seven excess rows. Across the whole run, counting confirmations alone would have scored Check then send as 80 of 80 even though 50 tickets had duplicate effects.

**A claim can hide two different failures.** Compare [before sending](https://dmoliveira.github.io/agent-swarm-atlas/crash.html?rule=claim&cut=before#replay) and [after writing](https://dmoliveira.github.io/agent-swarm-atlas/crash.html?rule=claim&cut=between#replay). Both leave a local claim. In 20 cases the receiver had nothing and in another 20 it had one row. All 40 were unconfirmed. Against Check then send the claim policy gained 30 previously failed tickets and lost 20 previously successful tickets, so the matched check flags a regression despite the increase in total successes.

**A pending record helps the sender recover.** It fixes the lost jobs before the first send. After a receiver commit it can provoke a second write because the first receipt never reached the sender. Enforcing a unique operation key at the receiver kept the recovery send from adding another row.

**Saving requests did not reduce measured wall time.** Both keyed strategies met the combined criterion on 80 of 80 tickets. Receiver key alone took extra turns at equal accuracy on 45 of 80 matched tickets, the three multi-worker counts across three schedules with initial sends and five repetitions. Pending + key used 165 fewer sends (62.3%) but took 31.84 seconds in total against 31.03 seconds for Receiver key. The [paired evaluator](../docs/crash/matched.json) flags this aggregate timing regression and the reverse comparison's increase in turns. One initial dispatch plus each send gives 180 versus 345 turns. The timer includes local process startup, recovery and snapshot reads under variable host load. No network or model latency enters the experiment.

### Interpreting the traces

- Each of 400 child processes served a single trial. The 100 controls returned normally. Exit codes 71, 72 and 73 mark the three forced exits. Immediately before each exit a diagnostic pipe carries the thread observations to the parent. Recovery reads only persisted state. It does not use the diagnostic records.
- Each policy used independent files for its sender and receiver, isolated by ticket ID. The sender state is empty, claimed, pending or done. A receiver row represents the entire effect and holds its receipt. The keyed policy uses a unique token equal to the test ticket, so a repeated insert returns the same receipt. Other policies use a null token. The pending state models one delivery record, without any larger business transaction.
- Each thread has its own connections. Thread order and winning worker can vary. The barriers deliberately expose one high-contention interleaving. There is no power failure, database corruption, key expiration, conflicting payload, partial batch, or concurrent recovery. A separate destination such as an email service must itself recognize repeated operations. These results establish behavior on the selected schedules only.

### Research and implementation checks

[Compare four papers](https://dmoliveira.github.io/agent-swarm-atlas/results.html?lab=crash&view=table#research). [Yu et al.](https://arxiv.org/abs/2610.08101) examine what an execution record can prove. [AgentRewind](https://arxiv.org/abs/2608.14380) studies recovery from matched failed states ([code](https://github.com/Futuresis/replay-agent-recorder), [MettleBench](https://github.com/Kelvin-Coffee/MettleBench)). [Wang et al.](https://arxiv.org/abs/2608.10502) measure both immediate repair and recurrence ([code](https://github.com/xiaoqi-7/memory-rollback)). [Beldi](https://arxiv.org/abs/2010.06706) is an earlier serverless systems reference ([code](https://github.com/eniac/Beldi)). The local trial is a separate experiment.

For a production workflow, first name the effect and the operation identifier. Check the [AWS outbox pattern](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) for the separation between publishing and consuming. For [Inngest](https://www.inngest.com/docs/durable-execution/guides-and-advanced/idempotency), verify the scope and lifetime of each key. For [Temporal](https://docs.temporal.io/activity-definition#idempotency), repeat the test at an Activity boundary. These are checks to try, not measured rankings.

### Reproduce

The [offline test](../tests/check_crash.py) checks every thread decision, exit code, stored row, recovery action and final state. It regenerates all 125 aggregate rows without starting a child process. The [runner](crash.py) and [scorer](crash_scores.py) use only the Python standard library. The collection command requires a system with the Python `forkserver` start method. Run from the repository root.

```sh
python3.12 tests/check_crash.py
out=$(mktemp -d)
python3.12 bench/crash.py "$out/trials.json"
python3.12 bench/crash_scores.py --source "$out/trials.json" --out "$out"
head -6 "$out/scores.csv"
```

An optional `--tool` path to a compatible `evaluate_efficiency.py` regenerates matched diagnostics. The scorer uses one row per combination of worker filter, exit filter and policy. Choose one filter combination before aggregating. Rows labelled `all` include the narrower groups.
