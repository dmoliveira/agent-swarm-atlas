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

[Follow-up experiment](CRASH.md) · [Race up to eight workers](https://dmoliveira.github.io/agent-swarm-atlas/crash.html) and inspect the two databases after an actual child process exit.

## What happened

[Replay the traces](https://dmoliveira.github.io/agent-swarm-atlas/receipts.html) · [First design](https://github.com/dmoliveira/agent-swarm-atlas/tree/72bed81/bench) · [Follow-up design and original data](https://github.com/dmoliveira/agent-swarm-atlas/tree/d7c7b97/bench) · [Scores](../docs/receipts/scores.csv) · [Matched diagnostics](../docs/receipts/matched.json)

### Initial run · 252 trials

| Policy | Receipt | Exactly one row | Both | Two rows | No row | Sends + reads | Extra¹ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Stop | 6 | 36 | 6 | 0 | 6 | 42 + 0 | 0 |
| Resend | 36 | 12 | 12 | 30 | 0 | 78 + 0 | 0 |
| Look up | 42 | 30 | 30 | 12 | 0 | 60 + 36 | 18 |
| Key on retry | 36 | 12 | 12 | 30 | 0 | 78 + 0 | 0 |
| Memory key | 36 | 36 | 30 | 6 | 0 | 78 + 0 | 0 |
| SQLite key | 36 | 42 | 36 | 0 | 0 | 78 + 0 | 0 |

Each row covers 42 tickets. Blind resends produced 30 duplicates. On 24 of these the client still received a valid acknowledgement. The remaining six lost both replies. Adding a key only on retry repeated the same error because the first operation had no key.

Reconciliation by lookup alone avoided duplicates when the record was visible. It failed in two schedules. [A stale read](https://dmoliveira.github.io/agent-swarm-atlas/receipts.html?fault=stale&left=lookup#replay) hid an existing write. [A delayed original](https://dmoliveira.github.io/agent-swarm-atlas/receipts.html?fault=pending&left=lookup#replay) arrived after the retry had been accepted. A lookup miss could mean the first operation failed, was still pending or had already finished.

The memory cache broke down after [state loss](https://dmoliveira.github.io/agent-swarm-atlas/receipts.html?fault=reset&left=memory#replay). A unique key on the SQLite row prevented that duplicate. Yet six SQLite tickets still lacked confirmation after both sends lost their replies.

### Exploratory follow-up · 126 additional trials

| Policy | Receipt | Exactly one row | Both | Sends | Reads | Total | Extra¹ |
|---|---:|---:|---:|---:|---:|---:|---:|
| SQLite key | 36 | 42 | 36 | 78 | 0 | 78 | 0 |
| Read first | 42 | 42 | 42 | 60 | 36 | 96 | 18 |
| Read last | 42 | 42 | 42 | 78 | 6 | 84 | 6 |

¹ Extra counts tickets with more requests at an equal or better combined outcome than Resend in the initial experiment or SQLite key in the follow-up. The comparison matches on schedule and repetition. One send or one lookup counts as one turn. Both read strategies took additional turns for six more confirmations. Relative to Read last, Read first added 12 requests overall at identical combined accuracy. The [host evaluator](../docs/receipts/matched.json) flagged this turn increase even though Read first took less aggregate client time. Latency includes local load, slow responses and fast failures. The timer ends when the client returns, before any delayed initial write settles. Use the ledger to score the eventual effect.

**What is a send worth?** Let one lookup cost one unit and one send cost `s` units. Read first costs `60s + 36` and Read last costs `78s + 6`. Their break-even point is `s = 5/3`. At equal cost Read last uses 12 fewer units. At double cost Read first saves six. [Change the price ratio](https://dmoliveira.github.io/agent-swarm-atlas/receipts.html#cost). These are hypothetical prices for measured counts.

### What the fixture leaves out

A2A 1.0 JSON-RPC transports each message. Neither its message ID nor HTTP 503 supplies the application contract we tested. The agent receives a ticket and an optional operation key. The fixture keeps keys in a map or enforces uniqueness on the same SQLite row as the write. Each ticket is isolated. The record endpoint is a local test extension. The delayed case holds an operation until the client returns, then applies it in the harness. Clearing memory and reopening SQLite is a simulated reset. There is no actual worker crash, overlapping database transaction, lost lookup, key expiry or external side effect.

A uniqueness constraint in this local database would not prevent a second write to a separate remote service. The party that performs that write must recognize retries or provide another way to reconcile them. The selector on the page changes how these recorded effects are scored. It cannot estimate how often a production service fails. The follow-up was motivated by the first results and uses the same seven schedules.

### Connection to other work

- [LIMBO](https://arxiv.org/abs/2609.29095) · [Code](https://github.com/jaxblack/limbo-bench) · Vary when an outstanding write becomes visible.
- [SafeRetry-Bench](https://arxiv.org/abs/2612.22975) · [Code](https://github.com/markd88/saferetry-bench) · Check when the caller first supplies a key and which operation the lookup identifies.
- [UndoBench](https://arxiv.org/abs/2610.05622) · [Code](https://github.com/tradertanmay/undobench) · Evaluate recovery separately from clean execution.
- [Loud Failures, Quiet Failures](https://arxiv.org/abs/2610.10062) · Inspect apparently successful results against independent state.

These papers measure model behavior. Here a deterministic client follows fixed rules. The [implementation guide](https://dmoliveira.github.io/agent-swarm-atlas/receipts.html#tools) connects this distinction to [Temporal Activities](https://docs.temporal.io/activity-definition#idempotency), [Restate steps](https://docs.restate.dev/develop/python/durable-steps) and [Trigger.dev task triggers](https://trigger.dev/docs/idempotency). We did not benchmark these platforms.

### Reproduce

[JavaScript client](bridge/receipts.mjs) · [Python worker and fault wrapper](bridge/receipts.py) · [Scorer](bridge/score_receipts.py) · [Initial records](../docs/receipts/trials.json) · [Follow-up records](../docs/receipts/follow.json)

From the repository root, `python3.12 tests/check_receipts.py` checks all event sequences, message IDs, keys, replies, final rows and CSV scores offline. To collect new data, use Python 3.12 and Node 26. The fixture binds only to loopback. It writes to new files and discards the temporary SQLite database. The saved captures include Python, Node, SQLite and SDK versions.

```sh
run_dir=$(mktemp -d)
python3.12 -m venv "$run_dir/env"
"$run_dir/env/bin/python" -m pip install -r bench/bridge/requirements.txt
npm ci --ignore-scripts --prefix bench/bridge
"$run_dir/env/bin/python" bench/bridge/receipts.py --out "$run_dir/trials.json"
"$run_dir/env/bin/python" bench/bridge/receipts.py --follow --out "$run_dir/follow.json"
python3.12 bench/bridge/score_receipts.py --source "$run_dir" --out "$run_dir"
cat "$run_dir/scores.csv"
```

Pass `--tool` with a compatible `evaluate_efficiency.py` path to the scorer to regenerate matched diagnostics. All eight comparisons are preserved, including regressions.
