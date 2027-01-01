# SQLite repair protocol

Each issue starts with a plausible faulty query, a schema, four sample stores and four sample orders. One attempt must return a single query that gives the expected ordered rows on five inputs. The sample is public. Four further inputs cover duplicate values, ties, nulls, an empty database, refunds and stores without sales. They are withheld from generation and voting, then published for review. The eight synthetic issues are the units of generalization. Three repeats measure sensitivity to sampling on that same small set.

A pass means agreement with the reference on these inputs, not semantic equivalence. Read the [fixtures](repairs.py) before generalizing. SQLite compares the resulting Python tuples, so numeric types with equal values match. Tests check row order but ignore column names. The evaluator allows one SELECT or WITH statement on an isolated in-memory database, with a function allowlist, query-only mode, row and instruction limits. A valid unsupported operation or extra prose can fail. Only use these scripts with trusted local data.

## Local setup

Use Python 3.12 and llama.cpp build 13368 (7b923e60a). The original runs used macOS arm64, four server slots, three CPU threads, default hardware acceleration and one model at a time. Download the two GGUF files separately. Verify the SHA-256 values before loading.

| Model | File pinned to upstream revision | SHA-256 |
| --- | --- | --- |
| 1.5B | [Qwen2.5 Coder Instruct Q4_K_M](https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF/resolve/f86cb2c1fa58255f8052cc32aeede1b7482d4361/qwen2.5-coder-1.5b-instruct-q4_k_m.gguf) | cc324af070c2ecbfd324a30884d2f951a7ff756aba85cb811a6ec436933bb046 |
| 3B | [Qwen2.5 Coder Instruct Q4_K_M](https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct-GGUF/resolve/f74adce6aa16316c625447af059dbebe4983757c/qwen2.5-coder-3b-instruct-q4_k_m.gguf) | 724fb256bec1ff062b2f65e4569e871ad2e95ab2a3989723d1769c54294730b7 |

Start this server for each model. Substitute its file and use the matching alias (1.5B or 3B). Stop the server before switching.

```sh
llama-server -m MODEL.gguf --alias 1.5B --host 127.0.0.1 --port 18473 -np 4 -c 8192 -t 3
```

From the repository root, run each command while its model is loaded. Output files must be new. The first two commands below run once for setup and fixture checks.

```sh
mkdir -p trial-output
python3 bench/repairs.py
python3 bench/race.py --model 1.5B --out trial-output/model15.jsonl
python3 bench/race.py --model 3B --out trial-output/model3.jsonl
python3 bench/report.py --dir trial-output
```

The direct runs use the standard library. Temperature is 0.4, with 170 output tokens, no prompt cache and a semicolon stop. Seeds start at 1000, increase by ten per repeat and by one per extra worker. A separate warm-up precedes the timed run. We shuffle trial order with seed 104. The model comparison ran sequentially, so time and machine load may confound latency. Median and nearest-rank p95 cover the whole request and selection, excluding scoring. Prices are not measured.

## Verify the publication

Run `python3 tests/check_repairs.py` to recompute choices, scores, aggregate tables and matched gains and losses without weights. Run `python3 bench/report.py --dir trial-output --tool /path/to/evaluate_efficiency.py` to also produce the optional host efficiency verdicts. Every generation counts as one turn. Extra turns at equal or better binary accuracy include ties on incorrect answers. The reference is the first model in the direct comparison and single-worker Python in the framework sweep.
