# SQLite repair protocol

Each issue starts with a plausible faulty query, a schema, four sample stores and four sample orders. One attempt must return a single query that gives the expected ordered rows on five inputs. The paragraph below describes the original five-check protocol. Version 3.1 adds a sixth regression case, documented at the end. The sample is public. Four further inputs cover duplicate values, ties, nulls, an empty database, refunds and stores without sales. They are withheld from generation and voting, then published for review. The eight synthetic issues are the units of generalization. Three repeats measure sensitivity to sampling on that same small set.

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

## Matched orchestration runs

Install the pinned versions in an isolated Python 3.12 environment. Start the local 1.5B server above. Leave tracing disabled for this local run.

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r bench/requirements.txt
.venv/bin/python bench/engine_test.py
.venv/bin/python bench/race.py --model 1.5B --frameworks --widths 1 2 4 --out trial-output/race.jsonl
.venv/bin/python bench/report.py --dir trial-output
```

Run the framework sweep between the two model runs to match the recorded order. [LangGraph](https://github.com/langchain-ai/langgraph) fans out with Send and joins via a list reducer. [LlamaIndex Workflows](https://github.com/run-llama/workflows-py) dispatches typed events to four available workers and collects a complete batch. Python dispatches concurrent threads through asyncio. The graph is compiled once. A new event workflow is constructed per trial. All three call the same generation and selection functions, using the same worker seeds for each matched task. No agent sees another worker's query.

The vote counts identical ordered results on the visible sample. It excludes invalid queries, chooses the lowest seed on a tie and falls back to worker one if every submission is invalid. With two valid workers and a split vote this amounts to keeping the first. Repeated inference with the same seeds can still differ under concurrent batching. This is an end-to-end comparison of these implementations and one workload, not a measurement of isolated scheduling overhead or an evaluation of other framework features.

### Observed limits

At each width the three runtimes selected identical SQL on every matched attempt. The only fully solved ticket was repeat sales. Four workers passed two repeats of that ticket, versus one repeat with a solo worker. The four-worker arm used 28,733 tokens against 7,150 for one. Median latency differences changed direction across widths. The standalone model sweep and the framework sweep even timed the same single-worker Python setup differently. Avoid inferring a framework speed advantage from these trials.

## Explore your own runs privately

After the three sweeps finish, build an isolated dashboard from the three JSONL files. To try this without models, substitute `docs/experiments` as the source directory. Use a fresh destination. The command verifies the dispatch seeds, vote, SQL results, token totals and complete set of arms before generating new tables. Only the designated SQL views use the new trials. The historical pilot and reviewed research remain unchanged.

```sh
python3 bench/preview.py trial-output trial-output/site
python3 -m http.server 8765 --bind 127.0.0.1 --directory trial-output/site
```

Open [the local leaderboard](http://127.0.0.1:8765/leaderboard.html). Choose a row to inspect its paired predictions. The dashboard reads files from the local web server. The research radar separately requests public metadata from GitHub. The preview does not upload results. Trial output is ignored by Git.

Continuous replay checks run on pushes and pull requests to main. They regrade the SQL predictions and regenerate the original pilot summaries without inference. The separate Monday feed job uses GitHub's repository metadata and the arXiv Atom API. Each valid refresh commits a JSON snapshot to the research-data branch. Missing repositories are marked unavailable. An empty paper feed, malformed response or more than five missing repositories aborts the refresh. The reviewed catalog is unchanged.

## Reading the recorded evidence

Under the original five checks, the 3B direct model passed five trials across repeat sales and latest receipt, including four gains and no losses relative to the smaller model. Six other replies matched the sample but failed at least one hidden check. The 1.5B model passed just once. The 3B model used 7,194 tokens against 7,150 and median time rose from 1.04 to 1.62 seconds. The [paired efficiency report](../docs/experiments/models-efficiency.json) flags resource regressions even when accuracy improves. In the [framework report](../docs/experiments/race-efficiency.json) the two- and four-worker arms used extra turns in all 24 matched trials at equal or better correctness, mostly ties on misses.

## Selection audit · v3.1

Run `python3 bench/selection.py` from the root to regenerate `selection.json`, `models-audit.csv` and `race-audit.csv` from all 552 saved worker replies. The data includes the 48 single-model attempts and the workers in 216 framework trials. No new inference was performed. The original traces, CSVs and host efficiency verdicts retain five-check scores. The published pages default to six checks and allow switching to the original scoring. The summaries use the same time and token observations. Use `python3 tests/check_repairs.py` to compare regenerated files with the published evidence.

The highest paid order ID matched the latest date on the original fixtures. In the new fixture, paid order 3 predates orders 1 and 2. Store 1 must return order 2 after the tie-break. We added this fixture after inspecting replies. It is a post-hoc regression check, not independent evidence of generalization. Two 3B answers failed this additional check. The remaining three passes all solved repeat sales. No selected framework trial changed score.

The [vote audit](https://dmoliveira.github.io/agent-swarm-atlas/selection.html) groups candidates by ordered output on the visible input alone. SQL errors and evaluator limits both count as invalid. A split vote retains the earliest worker in a leading group. The optional sample-key comparison uses a known expected output for the visible sample. Best possible uses all grading labels and is an upper bound over the generated candidates. These are diagnostic replays with the same generated pool, not additional timed trials.

Two workers missed a passing repair on repeat sales attempt 3. Four workers recovered that attempt but had no passing query on 22 of 24 attempts. These counts are the same in each runtime. Four-worker runs used 28,733 tokens per runtime. The next experiment should test whether diverse prompts or tools increase the number of attempts with at least one pass, using a predeclared test set.

### Unanimous sample outputs

[Replay the agreement audit](https://dmoliveira.github.io/agent-swarm-atlas/selection.html#agreement) or [download the counts](../docs/experiments/agreement.csv). Run `python3 scripts/agreement.py --check` from the repository root to verify the CSV against the saved grades. Omit `--check` to rebuild.

Within each runtime and worker count, keep only attempts with one shared nonzero output group. This excludes invalid replies and includes different queries that produced the same ordered sample rows. Classify the selected query by its first failed check, separating sample failures from later failures. All remaining queries passed the configured checks.

For the six-check Python replay, two workers agreed 15 times in 24 attempts. Nine agreed on an incorrect sample. Of the six sample passes, five failed later. With four workers, six of 24 agreed, three missed the sample and two of the three sample passes failed later. The selected query passed every check in one unanimous attempt at each width. Runtime totals match and share seeds, so keep them separate. Agreement on a fixture gives little assurance about other inputs in this small example. Test a second fixture before accepting a unanimous output.

### What does a second test buy?

[Open the replay](https://dmoliveira.github.io/agent-swarm-atlas/verification.html) · [Download 96 settings](../docs/experiments/verification.csv) · [Compare four studies](https://dmoliveira.github.io/agent-swarm-atlas/results.html?lab=verification&view=table#research)

Run `python3 bench/verification.py --check` from the repository root. Omit `--check` to regenerate the CSV. The script re-executes the frozen SQL for 144 multi-worker attempts and checks the original grades. No model calls are required.

For each runtime and width, reserve the visible input and one probe (2 nulls and ties, 3 refunds, 4 empty data, 5 missing and zero values). Apply every rule to the same pool and score each selected query on the four remaining inputs. The post-hoc late receipt check always contributes to scoring. Changing the probe also changes the scoring set. Compare rows within a setting. Repeated seeds, tasks and probes preclude pooling the 96 rows as independent observations.

| Rule | Selection | Candidate executions per attempt | Known outputs |
|---|---|---:|---:|
| Sample vote | Largest valid group by ordered sample rows | W | 0 |
| Two-input vote | Largest group matching on both inputs, falling back to sample vote if all pairs are invalid | 2W | 0 |
| Sample key | First sample match, otherwise sample vote | W | 1 |
| Two keys | First match on both inputs, otherwise sample key rule | 2W | 2 |

W counts workers. Ties favor the earliest worker. Execution counts assume a full scan and exclude reference queries, scoring and generation. They do not predict wall time. A changed pick can still pass or still fail. Rescues and losses count only changes in pass status relative to the sample vote.

The two-worker sample key rescued repeat sales attempt 3. With four workers, the refund probe exposed a split on repeat sales attempt 2. Workers 2–4 returned an extra row for store 1, so the joint vote displaced the correct worker 1. The key distinguished the outputs. A useful next test would freeze independently authored answer keys before generating fresh tasks and record the cost of producing them.
