# Lost receipts and duplicate work

## Design fixed before scoring

The [handoff study](BRIDGE.md) refused obsolete requests before dispatch. What if the client sees the same error whether the write landed or not? Run one JavaScript A2A client and one Python A2A worker with the same SDK pins. A local wrapper returns HTTP 503 in place of a receipt. A committed effect is a row in a temporary SQLite ledger. A reply alone cannot establish how many effects occurred.

Six policies run in cyclic order over six repetitions of seven fixed schedules. Each policy starts with an empty cache and a separate database namespace per ticket. Reuse a discovered client across tickets, exclude discovery, give each send a new message ID and keep the business ticket unchanged. Only the fixture's 503 can trigger one recovery step. No model or external service participates.

- **Stop** leaves the outcome unresolved.
- **Resend** sends once more without a key.
- **Look up** checks a custom operation record once and resends only on a miss.
- **Key on retry** supplies a persistent key only on the second send.
- **Memory key** supplies the same key from the first send and checks a volatile map.
- **SQLite key** supplies the same key from the first send and checks a unique index in the same SQLite write as the effect. Duplicate attempts return the stored receipt.

Schedules are a clean send, refusal before work, lost reply after commit, lost reply with a stale lookup, delayed first write applied after client recovery, lost reply followed by clearing memory and reopening the database, and suppression of both send replies after work. The last schedule leaves the lookup path available. Clearing memory simulates state loss without restarting either process.

Primary success requires the exact receipt and exactly one committed effect after delayed writes settle. Report receipts, no effect, one effect, duplicates, unresolved outcomes, writes and lookups separately. Compare each strategy with Resend on the same schedule and repetition. Count every send and lookup as a turn, flag extra turns at equal or better binary outcome and report elapsed client time separately. Repetitions vary order, not the distinct schedules. Never interpret the equal weights as deployment frequencies.

## Follow-up design after the first capture

The first SQLite run left six tickets unconfirmed when both replies were suppressed. Keep those results. In a fresh process run the SQLite reference again alongside two additions on all seven schedules, rotating three policies twice over six repetitions. **Read first** looks up the record after the first 503 and resends with the original SQLite key on a miss. **Read last** resends with that key first and checks the record only if both replies are missing. Each permits at most one lookup and one retry. Compare both with the fresh reference and each other on the same metrics. This comparison is exploratory. It assumes an available record lookup even when both send replies disappear.
