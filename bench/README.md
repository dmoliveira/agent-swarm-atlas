# Reproduce the local benchmark

[Research handbook](../HANDBOOK.md) · [All 17 experiments](https://dmoliveira.github.io/agent-swarm-atlas/handbook.html#studies) · [Silent swaps](HANDOFFS.md) · [Repair decisions](REMAP.md)

[SQL repair experiments](SQL.md) · [Interactive results](https://dmoliveira.github.io/agent-swarm-atlas/repairs.html)

[Open the dashboard](https://dmoliveira.github.io/agent-swarm-atlas/benchmark.html) · [Frozen configuration](../docs/runs/config.json) · [Summary](../docs/runs/summary.csv)

The pilot compares coordination rules on small Python fixtures. It uses direct model inference through llama.cpp. The directory covers 191 profiles. The inference pilot tests coordination strategies independently of those implementations and the published paper experiments. All recorded trials ran locally on macOS arm64. Hardware, sampling, concurrent scheduling and warmup affect wall time. Each arm has six tasks and three repeats. No cloud account, GPU charge or electricity price enters the measured results.

## Competing workers and crashes

[Replay a process exit](https://dmoliveira.github.io/agent-swarm-atlas/crash.html) or run `python3.12 tests/check_crash.py` from the repository root. The [study](CRASH.md) separates the sender’s record from the receiver’s actual writes.

## Lost receipts

[Trace a retry](https://dmoliveira.github.io/agent-swarm-atlas/receipts.html) across a JavaScript client, a Python worker and a SQLite ledger. Run `python3.12 tests/check_receipts.py` to check 378 trials offline. The [protocol](RECEIPTS.md) separates the initial capture from its follow-up.

## Cross-language A2A handoffs

The [handoff study](BRIDGE.md) uses the official JavaScript and Python SDKs and a deterministic receipt. [Replay the messages](https://dmoliveira.github.io/agent-swarm-atlas/bridge.html) or run `python3.12 tests/check_bridge.py` from the repository root to audit all 2,304 saved records offline.

## Replay the scheduling studies

The [queue](QUEUES.md), [dispatch](DISPATCH.md), [value](VALUE.md), [workflow](WORKFLOWS.md) and [tool concurrency](CAPACITY.md) experiments run separately from the inference pilot. Each report describes its unit of work and limits. For the [Concurrency lab](https://dmoliveira.github.io/agent-swarm-atlas/capacity.html), run `python3.12 tests/check_capacity.py` from the root. The offline replay uses the published blocks of rounded waits and checks 216 earlier schedules as controls.

To reproduce the preceding experiment using pooled timing counts, run `python3.12 tests/check_workflows.py`. The [Workflow lab](https://dmoliveira.github.io/agent-swarm-atlas/workflows.html) links to the underlying data and eight scheduling rules.

## Validate the existing evidence

Use Python 3.11 or newer and Git with `merge-tree --write-tree`. Run in the checkout root. These commands regenerate derived files from saved predictions without models. The last command reruns real temporary Git operations.

```sh
python3 bench/analyze.py
python3 bench/intervals.py
python3 bench/replay.py
```

The optional argument to analyze.py is a local path to the host's evaluate_efficiency.py. It compares paired IDs against solo, and then compares the two prompt formats for each coding arm. The included [verdicts](../docs/runs/efficiency.json) flag lost coverage and extra turns. Calls count as turns. Cache reuse is disabled and provider cost is unknown. The dashboard also counts individual instances of extra turns at equal or better binary correctness, including failure ties.

Each task contributes one mean paired difference over three repeats. The interval script computes empirical 2.5th and 97.5th percentiles of all six-task bootstrap resamples with replacement. These are exploratory intervals from a tiny, deliberately constructed suite. A zero-width interval means the observed task differences did not vary. It does not establish general equivalence.

## Run new predictions

Use the pinned [Coder](https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct-GGUF/tree/ebb2015119c907b064c512bf053e945850b5875f) and [general](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/tree/9217f5db79a29953eb74d5343926648285ec7e67) model files. Check the exact names and SHA-256 values in config.json. The originals ran llama.cpp build 13368. From the model directory run these commands in separate terminals.

```sh
llama-server -m qwen2.5-coder-0.5b-instruct-q4_k_m.gguf --host 127.0.0.1 --port 18471 -np 4 -c 4096 -t 3 --alias coder
llama-server -m qwen2.5-0.5b-instruct-q4_k_m.gguf --host 127.0.0.1 --port 18472 -np 2 -c 2048 -t 2 --alias general
```

From the repository root use a new directory. Output paths must not exist. Scripts refuse to overwrite earlier predictions.

```sh
mkdir trial-output
python3 bench/run.py --arms solo general --repeats 1 --out trial-output/warmup.jsonl
python3 bench/run.py --out trial-output/local.jsonl
```

Stop both servers and restart just the coder before each of the two coding commands to match the pilot. Stop it after use.

```sh
python3 bench/coding.py trial-output/coding.jsonl
python3 bench/coding.py trial-output/neutral.jsonl --neutral
```

To analyze new logs, use a separate disposable copy of the repository, place the three files in its docs/runs folder and regenerate the derived files. Keep the original release files intact. Dashboard headline text describes the original runs.

### What varies

- **Patch selection** uses six fixed pairs of Python functions. Each repeat shuffles the four options. Every worker receives the complete task. The grammar constrains a response to one letter. Only predefined source strings are written. Tests execute those known functions on three inputs. The original rounding fixture used −2, 0 and 3, so truncation and floor division both passed. Revision 2 uses −3, 0 and 3 and updates the target outputs. The original 270 runs are available under docs/runs/superseded and excluded from primary analyses. The superseded summary references the same coding and neutral traces as the primary suite. Expected outputs are in the prompt. Success here measures constrained selection on visible examples.
- **Team size** ranges from 1 to 16. Plurality ties go to the first vote. In particular, a two-worker vote always keeps the first response. Mixed uses Coder then general. General alone uses the second model. More workers than server slots queue. The 16-worker arm is not 16 physical processors.
- **Strategy** includes sequential revision, reflection, a reviewer, peer aggregation, peer revision after sharing two proposals, and a four-proposal tournament. A bracket pick outside the eligible pair falls back to its first entry. The memory treatments pass one note in a prompt or through a JSON round trip. They do not test long-term recall.
- **Coding** uses six other tasks. Solo writes two expressions in one response. Peers split the functions. The lead sees the helper's expression before completing the second. Each expression is interpreted through a restricted syntax tree against 19 integers. Unsupported syntax and wrong formatting can fail even for a mathematically valid idea. The neutral variant drops example answers. Regrading added support for x**2 only and retained three original failures in initial_outcome. The same inputs and model replies are used. The follow-up was prompted by observed copying and has no independent holdout.
- **Files** are written in separate or shared layouts. The selection harness serializes writes after inference and always installs the final selection. The coding harness merges by function key. They cannot estimate real conflicts. replay.py independently pairs both file policies for identical saved choices. Adjacent lines deliberately trigger Git overlap, while disjoint files act as the control.
- **Budgets** use identical acceptance ceilings per suite, not identical actual spending. The logged wall clock includes inference, queueing and local grading but excludes model startup and initial Git fixture creation. Each prompt's inputs and output are counted. Changing the dashboard budget only rescores completed traces. Price estimates use configurable USD per million tokens with no hidden discounts. No retries were scheduled. Latency p95 at n=18 is the slowest observed task.

### External provider support

run.py accepts two explicit `--urls` and two `--models` for a local and HTTPS chat-completions service. It uses ATLAS_PROVIDER_KEY only for the selected HTTPS provider. Use the mixed arm only with a compatible endpoint that accepts seeds, returns usage and supports one-token replies. Remote calls send the fixed synthetic prompts and may incur costs. The remote path lacks the local grammar constraint, so record invalid replies separately and validate parity before interpreting a mixed-provider comparison. There is no hosted result in this release.

## Building the documentation

The [offline fieldbook](../docs/fieldbook.html) combines the [experiment handbook](../HANDBOOK.md), [research notes](../docs/research.json), [tool snapshot](../docs/catalog.csv), [architecture map](../architecture-map.csv) and [technique scores](../docs/results.json). Edit the reviewed sources first. The fieldbook links to external material without copying repositories or papers.

```sh
python3 scripts/handbook.py
python3 scripts/reader.py
python3 scripts/handbook.py --check
python3 scripts/reader.py --check
python3 tests/validate.py
```

For an optional print edition, with Playwright and its Chromium browser installed, run `node scripts/fieldbook-pdf.cjs fieldbook.pdf` from the repository root. The export runs offline and checks internal links. Verify all four sections and the printed selection before release.

## Checking site navigation

With Playwright and Chromium installed, run `node tests/navigation.cjs` from the repository root. The test starts a local server, compares the menu destinations with all HTML pages, opens each page at 320 pixels and checks the offline fieldbook's chapter navigation. Run `node tests/pages.cjs` for the four-width interaction suite.
