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
