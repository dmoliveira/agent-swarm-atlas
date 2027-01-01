# Silent swaps in four-field handoffs

[Interactive cases](https://dmoliveira.github.io/agent-swarm-atlas/handoffs.html) · [Scores](https://dmoliveira.github.io/agent-swarm-atlas/handoffs.html#scores) · [Raw CSV](../docs/handoffs.csv)

A receiving worker must copy A, B, C and D to their corresponding outputs. Every candidate uses every input exactly once. A missing-field check would pass every case.

## Construction

We enumerate 24 presentation orders × 24 alias assignments × four deterministic receivers. The assignments map A through D to a permutation of w, x, y and z. For example, xwyz means A has alias x and B has alias w. The four receivers follow the source label, always swap A with B, read in presentation order, or read in alphabetical alias order.

For each case we compare the original with an unchanged repeat, a left rotation of the presentation order, and a separate left rotation of the alias assignment. Both transformations preserve the intended public mapping. The comparison operates on resolved source identities. The column named either takes the union of both rewrite alerts.

SQLite executes the original projection on two trusted rows. The tied row contains (5, 5, 8, 8). The unique row contains (5, 6, 8, 9). The reference for each test is the unmodified row. A wrong original has a source sequence other than ABCD. The raw CSV records mappings in destination order, followed by binary flags.

| Check | Wrong originals flagged / 1,680 | Missed | Correct originals flagged / 624 |
|---|---:|---:|---:|
| Repeat unchanged | 0 | 1,680 | 0 |
| Rotate rows | 552 | 1,128 | 24 |
| Rotate aliases | 552 | 1,128 | 24 |
| Either rewrite | 1,104 | 576 | 48 |
| Equal pairs | 960 | 720 | 0 |
| Distinct values | 1,680 | 0 | 0 |

## Why the counts differ

- Each presentation-sensitive receiver starts correct in 24 of its 576 cases. A rewrite can break that correct mapping. A disagreement is evidence to investigate both interpretations.
- The fixed swap accounts for all 576 errors missed by both rewrites. It also leaves the tied row unchanged.
- Four permutations preserve the tied row, including the identity. The three incorrect ones each occur 24 times for each presentation-sensitive receiver. Those 144 misses plus the 576 fixed swaps explain all 720 tied-row misses.
- Distinct values expose every incorrect permutation by construction. This guarantee requires a trusted example and pure copying. Aggregation, joins, missing values and transformations need separate checks.

These counts describe an exhaustive synthetic grid. Equal weighting, deterministic behavior and injected errors prevent inference about production failure rates or model accuracy. The checks have different information requirements and execution costs. No token, runtime or model comparison was performed.

## Replay

Run with Python 3 and the standard SQLite module from the repository root.

```sh
python3 tests/check_handoffs.py
python3 bench/handoffs.py
git diff --exit-code docs/handoffs.csv
```

The test replays every row, derives the expected original mapping independently, checks the six totals for correct and incorrect cases and verifies that the distinct-value result matches the known permutation error.

## Research connection

[Ruiyang Huang and colleagues](https://arxiv.org/html/2612.51150v1) study equivalent rewrites, source tracing and the limits of agreement in GraphMeta. This small Atlas illustration uses no upstream benchmark data or model responses. See the [authors’ code](https://github.com/NoWall-572/GraphMeta), [dataset](https://huggingface.co/datasets/NoWall-572/graphmeta-bench) and [Atlas study summary](https://dmoliveira.github.io/agent-swarm-atlas/brief.html#handoffs).
