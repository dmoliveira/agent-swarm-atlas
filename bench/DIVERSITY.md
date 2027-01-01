# Diversity and verification · v3.2 protocol

This is a follow-up on the **same eight reporting tickets** as the [SQL pilot](SQL.md). Only the data fixtures for final scoring are new. We designed these after seeing earlier failures. Treat all results as exploratory engineering measurements. The 24 attempts per team are three seeded repeats of eight tasks.

## Decisions fixed before generation

1. Run a two-by-two comparison with Qwen2.5 Coder 1.5B Instruct Q4_K_M. Use four concurrent workers. Vary role labels and strategy instructions independently. Plain uses the original prompt, roles prepends a job title, methods prepends a solving instruction, both prepends both. Position and seed are fixed. This tests these prompt packages, including their extra tokens. It does not isolate diversity from prompt quality.
2. Compare with 3B alone and a mixed team. Replace the first plain worker with the archived Qwen2.5 Coder 3B answer to the same ticket, repeat and seed from [model3.jsonl](../docs/experiments/model3.jsonl). Do not time synthetic combinations. Also report the first small worker alone, using the first answer from the fresh plain batch. Neither solo is a fresh timed solo run. These replays share candidates.
3. Pick a winner by sample-output plurality, breaking ties by first appearance. Invalid samples have no vote. Fall back to the first reply if all are invalid. Separately simulate verification of each candidate on three labeled probe databases. Rank by exact matches to an independently written Python implementation, then apply the same sample vote among the leaders. Neither method may consult the final twelve fixtures. Account for three probe executions per candidate, with no model calls for checking. Correct labels are an additional resource.
4. Grade the selected answer on **all twelve** new databases using the SQLite reference query. Four are hand-built, eight generated with seed 32009. The Python specification and reference SQL must agree on every fixture before inference. Require every ordered row to match on every database. Count out-of-budget or unsupported SQL as incorrect. Preserve unselected candidates. Best available counts any pass and is a hindsight upper bound.
5. Primary contrast is each team's pass count versus plain voting. Pair by ticket and repeat. Report gains, losses, distinct tickets, available passes, changes from verification within each team, tokens and generation time. Count extra model calls at equal or better correctness, including failure ties. Omit timing for replays and compare like-for-like generation times separately from verification. Never add the two selections of the same pool as independent trials.

## Reproduction

Use the [pinned 1.5B server](SQL.md) with four slots, port 18473, alias 1.5B and no prompt caching. The original server uses llama.cpp build 13368 on macOS arm64. The harness warms up once, shuffles batch order with seed 320 and records all responses. Sampling and concurrent execution may vary. From the repository root with Python 3.12, use a fresh output folder.

```sh
mkdir -p trial-output/diversity
python3 bench/diversity.py > trial-output/diversity/protocol.json
cmp docs/diversity/protocol.json trial-output/diversity/protocol.json
python3 bench/diversity.py --out trial-output/diversity/batches.jsonl
python3 bench/diversity_report.py --dir trial-output/diversity
```

[Protocol](../docs/diversity/protocol.json) · [Task descriptions and original prompts](../docs/experiments/tasks.json) · [Evaluation code](diversity.py)

Only run on trusted synthetic inputs. The same restricted SQLite evaluator and resource limits apply as in the pilot. All times are local. Token counts include all candidates, including discarded ones.
