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

The [protocol commit](https://github.com/dmoliveira/agent-swarm-atlas/commit/ba36da3) fixes the prompts, order, seed rule, evaluator and datasets before the generation run. The local harness was run with Python 3.12. The bundled `batches.jsonl` contains the model replies in schedule order, with each batch's four candidates in seed order. In raw records, repeats start at zero. The dashboard adds one to the displayed attempt number.

## Reading the files

- [Summary](../docs/diversity/summary.csv) records a row for each team and selector. `selected` is the ordinary vote or the solo answer. `verified` uses the three additional labeled probes. The generation time and tokens in these rows describe the same batch and should be counted once. The p95 is the 23rd shortest of 24 batches.
- [Detailed checks](../docs/diversity/analysis.json) show worker indexes starting at zero, probe scores out of three, holdout scores out of twelve and the first mismatch per worker. A null query result indicates invalid SQL or an evaluator limit. The dashboard displays one-based worker numbers.
- [Paired efficiency verdicts](../docs/diversity/efficiency.json) use matched ticket and repeat IDs. By default the baseline is plain voting. The suffix `within` compares the same team's verification with its own vote. The suffix `vs-solo` uses the first small worker as baseline. Times are omitted for both sides when either side is a replay. Extra calls on ties include cases where both answers fail. Resource regression flags are possible even if correctness improves. The checker has no measured dollar price.
- To generate those optional verdicts for a new run, supply `--tool /path/to/evaluate_efficiency.py` to the report command. The built-in CSV and detailed replay require only Python's standard library. Run `python3 tests/check_diversity.py` to verify the frozen schedule, independent labels, saved choices and summary without model inference.

The twelve held-out databases were unavailable to selection. They share the same schemas and issue statements as the probes. The benchmark measures generalization across data inputs within the specified reporting tasks. Repeated seeds, a single hardware setup, fixed worker positions and the small number of tasks all limit interpretation. The labels for verification would have to be provided by a test suite or another trusted source in practice.

## Preview a new run

Pass a fresh directory to `--preview` to render the same interactive comparison from your own batches. Only the files used by the comparison are copied from the run directory. The archived 3B answers remain the reference for the mixed replay.

```sh
python3 bench/diversity_report.py --dir trial-output/diversity --preview trial-output/site32
python3 -m http.server 8765 --bind 127.0.0.1 --directory trial-output/site32
```

Open [the local comparison](http://127.0.0.1:8765/diversity.html). The preview never publishes new replies.

## Findings from the frozen run

| Team | Vote | Verify | Any worker passed | Total tokens |
| --- | ---: | ---: | ---: | ---: |
| Identical | 2 | 2 | 2 | 28,733 |
| Role names | 1 | 1 | 1 | 29,061 |
| Different methods | 0 | 1 | 3 | 30,883 |
| Roles and methods | 0 | 1 | 3 | 31,372 |
| Mixed replay | 3 | 3 | 3 | 28,777 |
| Solo 1.5B replay | 1 | — | 1 | 7,150 |
| Solo 3B replay | 3 | — | 3 | 7,194 |

Each denominator is 24. The 96 plain-worker replies reproduced the earlier direct four-worker SQL exactly. All four freshly generated team configurations used extra turns relative to solo 1.5B. Plain voting gained one pass but used 96 calls against 24. The mixed replay tied the 3B worker on the same three attempts while consuming about four times the tokens. The 3B worker was first, with priority on ties.

The two teams with varied methods had a passing candidate on two repeat-sales attempts and one empty-stores attempt each. Verification recovered only the empty-stores answer. All the repeat-sales candidates passed the probes. Case 11 exposed erroneous inclusion of a store with two payments on the same day. The vote retained a candidate that passed eleven checks and failed that one. A future trial could test probes for repeated events on the same date against a separately frozen holdout. We did not change the probes after seeing these misses.

Median batch generation took 1.895 seconds in the first 48 batches and 2.855 in the last 48, while median output tokens changed from 144.5 to 132.5. The first half included 16 plain and seven role batches. The second included eight plain and 17 role batches. Changing workload composition and system load limit timing comparisons. We did not measure a causal explanation.

### SQLite compatibility

The published details use SQLite 3.55.0. For roles and methods together, joint winners attempt 3, worker 2 orders by `amount` despite the preceding common table expression projecting only `id`. SQLite 3.55.0 executed that reply (2/12 checks and 1/3 probes). The Linux replay on 3.46.1 reported 0/12 and 0/3. Both classify it as a miss and select worker 1. The replay independently compiles the query to check for the exact missing-column error. Only in that case does it expect the precise alternate worker diagnostics. The complete decision object and summary CSV are still checked. The worker replies and published analysis remain unchanged.
