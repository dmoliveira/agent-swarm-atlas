# Cross-language A2A handoffs

## Design fixed before scoring

When can we reuse an agent’s advertised address? Run a JavaScript client (`@a2a-js/sdk` 1.3.0) against a Python server (`a2a-sdk` 1.4.1) on loopback, using A2A 1.0 JSON-RPC and a plain text receipt. Each message contains a unique synthetic ticket. The sole executor echoes it in an acknowledgement. Read the agent card at the same base address throughout. The agent’s advertised message endpoint may move from /a to /b. A test wrapper returns HTTP 410 for an old endpoint **before the executor receives the message**. This behavior belongs to the fixture. Do not infer that arbitrary failed deliveries are safe to repeat.

Compare four policies on twelve sequential tickets.

1. **Always discover** reads the card and constructs a client before every ticket. This is the reference.
2. **Reuse** reads once per batch and keeps that client.
3. **Every four** reads before tickets 1, 5 and 9.
4. **Refresh on rejection** starts like Reuse. On the fixture’s explicit pre-dispatch rejection, rediscover and resend once with the same message ID. Other errors do not trigger a retry.

One case holds the address fixed. Eleven cases retire /a after each possible interior boundary, from after ticket 1 through after ticket 11. Repeat each case four times, cyclically rotating the order of the four policies. Each policy starts a batch without a client. Node, Python, the HTTP connection pool and the server stay alive across batches. Use an unscored smoke test to check wiring. No model calls or external services participate.

Primary outcomes are exact matching receipts, requests for discovery, message sends including rejected attempts, and duplicate executions. Compare each policy to Always discover and compare refresh to Reuse. For the matched efficiency check, one send attempt counts as a turn. Report discovery reads separately. Flag any added turns at equal or better binary outcome. Include descriptive median and nearest-rank P95 client time in milliseconds, covering discovery, attempted delivery and recovery, excluding the harness control channel. Separate fixed and moving cases. Do not pool the two into a deployment estimate. Repeated timings on the same cases are not independent tasks.

[Follow-up experiment](RECEIPTS.md) · [Replay an ambiguous write](https://dmoliveira.github.io/agent-swarm-atlas/receipts.html) when the original request can finish before the reply is lost.

## Measured results

[Replay a rejected ticket](https://dmoliveira.github.io/agent-swarm-atlas/bridge.html?move=5&ticket=6&rule=retry#replay) · [Change the policy](https://dmoliveira.github.io/agent-swarm-atlas/bridge.html?move=5&ticket=6&rule=four#replay) · [Protocol before scoring](https://github.com/dmoliveira/agent-swarm-atlas/tree/5e69c94/bench)

**With one move per batch**, refreshing only after a known rejection delivered all 528 tickets with 660 HTTP requests. Looking up the address every fourth ticket used exactly as many requests and missed 72 tickets. The recovery rule used 44 fewer card reads and 44 more send attempts. The comparison with rediscovery on every ticket saved 396 requests out of 1,056 (37.5%).

| Discovery policy | Receipts | Misses | Card reads | Sends | HTTP total | Rejections | Extra sends at equal or better outcome¹ | Median ms | P95 ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Always discover | 528 | 0 | 528 | 528 | 1,056 | 0 | 0 | 16.361 | 306.009 |
| Reuse | 264 | 264 | 44 | 528 | 572 | 264 | 0 | 6.462 | 193.059 |
| Every four | 456 | 72 | 132 | 528 | 660 | 72 | 0 | 14.808 | 262.773 |
| Refresh on rejection | 528 | 0 | 88 | 572 | 660 | 44 | 44 | 15.463 | 299.384 |

¹ Relative to Always discover, matching move boundary, repetition and ticket. The [efficiency evaluator](../docs/bridge/efficiency.json) flags those 44 additional send attempts at unchanged accuracy. It also flags more sends and higher total latency against Reuse despite 264 recovered tickets. No duplicate worker executions were recorded. Of the 528 moving cases, 236 took longer under Refresh on rejection than Always discover. The clock includes quick failures, so a fast failure can improve a percentile.

**With a fixed address**, all four policies delivered 48 of 48. Reuse and Refresh on rejection each used four card reads and 48 sends. Every four used 12 reads and 48 sends. Always discover used 48 of each. No requests were rejected. Full timing data are in the [CSV](../docs/bridge/summary.csv).

### Why those counts occur

When the agent moves after ticket 5, a lookup on ticket 5 is already stale at ticket 6. The next periodic read happens on ticket 9, so tickets 6, 7 and 8 fail. If the move comes after ticket 8, the very next send reads the new address. Across the eleven possible move boundaries, a periodic check loses 3, 2, 1, 0, 3, 2, 1, 0, 3, 2 and 1 tickets per repetition. Four repetitions give 72 misses. Reuse loses all remaining tickets after each move, giving 4 × (11 + 10 + … + 1) = 264. Recovery gets one explicit rejection per moving batch, leading to 44 retries in total.

### Limits and follow-up

One worker, one fixed discovery URL, one endpoint change and a predictable refusal before the worker runs. The deliberate 410 is an agreement in the test harness. A timeout or missing receipt after a real side effect is ambiguous. Reconcile the operation with its status record before resubmitting, or use a service that deduplicates operations. The [retry simulation](https://dmoliveira.github.io/agent-swarm-atlas/recovery.html) explores that difference.

We measured application-level HTTP requests, not network connections, payload bytes or dollar costs. Node and Python ran on the same Apple silicon machine with variable host load. Policy order rotated, move order stayed fixed, and the same process pools remained warm. These timings do not support a production speed ranking. Four repetitions do not increase the number of distinct move boundaries. An extension could measure network delay, message bytes and server-side execution time independently.

### Run or audit

The saved environment used Python 3.12.16, Node 26.15.1 and the two versions above. The [client](bridge/client.mjs) and [server](bridge/run.py) use the official [JavaScript](https://github.com/a2aproject/a2a-js) and [Python](https://github.com/a2aproject/a2a-python) SDKs. From the repository root, audit the existing capture without network access or third-party packages.

```sh
python3.12 tests/check_bridge.py
```

To create a new capture in a separate directory, install the pinned dependencies. Running without `--out` performs a smoke test only. The scoring script reads the new file locally. It accepts an optional `--tool` path to a compatible `evaluate_efficiency.py` for paired diagnostics.

```sh
run_dir=$(mktemp -d)
python3.12 -m venv "$run_dir/env"
"$run_dir/env/bin/python" -m pip install -r bench/bridge/requirements.txt
npm ci --ignore-scripts --prefix bench/bridge
"$run_dir/env/bin/python" bench/bridge/run.py
"$run_dir/env/bin/python" bench/bridge/run.py --out "$run_dir/requests.json"
python3.12 bench/bridge/report.py --source "$run_dir/requests.json" --out "$run_dir"
cat "$run_dir/summary.csv"
```

[Raw ticket records](../docs/bridge/requests.json) · [Summary JSON](../docs/bridge/summary.json) · [Scorer](bridge/report.py) · [Four related studies](https://dmoliveira.github.io/agent-swarm-atlas/results.html?lab=bridge&view=table#research)

The papers examine related components under different conditions. [The Cost of a Hop](https://arxiv.org/abs/2610.04053) studies connection caching. [The Cost of Saying Hello](https://arxiv.org/abs/2610.30151) separates handshake phases. [Predoaia et al.](https://arxiv.org/abs/2607.23884) discuss ownership of task state. [ProtocolBench](https://arxiv.org/abs/2510.17149) compares recovery across protocols. Our test varies agent card discovery within a single protocol.
