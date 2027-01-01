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
