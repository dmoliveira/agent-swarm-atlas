# Agent Swarm Atlas · Research handbook

Start with a decision. Read the measured result alongside its limit, then open the scores or replay the check. Entries follow Atlas release order, newest first. Reused cases mean the trial counts cannot be added together.

[Read the complete fieldbook](https://dmoliveira.github.io/agent-swarm-atlas/fieldbook.html) · [Download the offline edition](https://github.com/dmoliveira/agent-swarm-atlas/releases/download/v4.9.0/fieldbook.html)

[Search the handbook](https://dmoliveira.github.io/agent-swarm-atlas/handbook.html) · [Download the evidence table](https://dmoliveira.github.io/agent-swarm-atlas/handbook.csv)

## Where to start

- **Research** · [64 follow-up studies](https://dmoliveira.github.io/agent-swarm-atlas/results.html?view=table#research) — Read author-reported results and check the cited paper for the baseline, unit and population.

- **Tools** · [191 software profiles](https://dmoliveira.github.io/agent-swarm-atlas/#software/table) — Check maintainers, license, hosting costs and release links. A profile alone does not establish performance.

- **Techniques** · [18 coordination patterns](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/ARCHITECTURES.md) — Follow the link from each architecture to its claim, paper, implementation and demo.

- **Methods** · [Reproduction guide](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/bench/README.md) — Separate offline checks of saved predictions from new inference. Check model revisions and fixtures before rerunning.

## Lessons for practice

**Adding workers** · Log individual candidates and the final choice. If every candidate fails, changing the vote cannot help. Track extra turns even when pass counts stay flat. [Open the experiment](https://dmoliveira.github.io/agent-swarm-atlas/diversity.html)

**Retrying a write** · Check whether the worker started. A rejected address and a missing reply require different recovery rules. Count committed effects separately from receipts. [Open the experiment](https://dmoliveira.github.io/agent-swarm-atlas/receipts.html)

**Choosing a scheduler** · Decide which deadlines matter and how much late work is worth. Compare a fixed rule before adding adaptive scheduling. [Open the experiment](https://dmoliveira.github.io/agent-swarm-atlas/value.html)

**Repairing a handoff** · Separate the warning from the repair. Track newly broken answers and cases held for review alongside fixes. [Open the experiment](https://dmoliveira.github.io/agent-swarm-atlas/remap.html)

## Reading the evidence

- **Model trial** · Local inference with recorded outputs. Some comparisons regrade the same replies.

- **Controlled test** · Executed code with deliberately chosen failures or inputs.

- **Replay** · New decisions scored on frozen cases without generating new answers.

- **Simulation** · An assumed schedule or network. Rounds and bytes are specific to the model.

Run the listed checks from the repository root. These verify saved data and do not request model inference. Related papers give context. Their results are separate from the local numbers.

## Which answer should survive a disagreement?

**Replay** · [Lab](https://dmoliveira.github.io/agent-swarm-atlas/remap.html) · [Scores](https://dmoliveira.github.io/agent-swarm-atlas/remap.csv) · [Methods](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/bench/REMAP.md) · [Check](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/tests/check_remap.py) · [Related paper](https://arxiv.org/abs/2612.51150)

**Tools** · Python, frozen four-field permutations

**Result** · Taking the first change fixed 48 and broke 48. With rows 0011 and 0101, selection returned 672 correct and held 1,632. Rewiring restored all 2,304.

**Lesson** · Report regressions and withheld answers alongside fixes. A selector cannot recover an absent candidate.

**Limit** · Rewiring needs trusted examples and stable one-to-one copies.

**Next test** · Introduce missing fields and track when the repair must abstain.

Check with `python3 tests/check_remap.py`.

## Can a stable answer hide a swap?

**Controlled test** · [Lab](https://dmoliveira.github.io/agent-swarm-atlas/handoffs.html) · [Scores](https://dmoliveira.github.io/agent-swarm-atlas/handoffs.csv) · [Methods](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/bench/HANDOFFS.md) · [Check](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/tests/check_handoffs.py) · [Related paper](https://arxiv.org/abs/2612.51150)

**Tools** · Python, SQLite, two equivalent rewrites

**Result** · Rewrites flagged 1,104 of 1,680 wrong originals and 48 of 624 correct originals. Distinct test values exposed all 1,680 errors.

**Lesson** · Use a trusted example before replacing an answer. Disagreement alone cannot identify which one failed.

**Limit** · Four rules receive equal weight. These are synthetic errors.

**Next test** · Try duplicate values and inspect which swaps disappear.

Check with `python3 tests/check_handoffs.py`.

## Who owns a write after a crash?

**Controlled test** · [Lab](https://dmoliveira.github.io/agent-swarm-atlas/crash.html) · [Scores](https://dmoliveira.github.io/agent-swarm-atlas/crash/scores.csv) · [Methods](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/bench/CRASH.md) · [Check](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/tests/check_crash.py) · [Related paper](https://arxiv.org/abs/2010.06706)

**Tools** · Python threads, child processes, two SQLite stores

**Result** · Check then send recorded 80 completions but 50 tickets had duplicate writes. Both receiver-key policies confirmed 80 single writes. Adding pending state cut attempts from 265 to 100.

**Lesson** · Store the operation key with the effect. Count writes at the receiver even when the sender says done.

**Limit** · Forced schedules on one host exclude distributed storage failures.

**Next test** · Repeat with a delayed acknowledgement and inspect independent receiver records.

Check with `python3 tests/check_crash.py`.

## When should a worker look up a lost receipt?

**Controlled test** · [Lab](https://dmoliveira.github.io/agent-swarm-atlas/receipts.html) · [Scores](https://dmoliveira.github.io/agent-swarm-atlas/receipts/scores.csv) · [Methods](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/bench/RECEIPTS.md) · [Check](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/tests/check_receipts.py) · [Related paper](https://arxiv.org/abs/2612.22975)

**Tools** · A2A, JavaScript client, Python worker, SQLite

**Result** · Blind retry returned 36 receipts for 42 tickets. Only 12 tickets had one write. With a key from the start, both lookup orders confirmed 42 single writes. Looking up last used 84 requests versus 96.

**Lesson** · Assign the key before the first send. Price sends and lookups separately.

**Limit** · Seven forced schedules. Looking up last required 18 more sends.

**Next test** · Compare send cost with the 5/3 lookup-cost break-even point.

Check with `python3 tests/check_receipts.py`.

## How often should clients refresh an address?

**Controlled test** · [Lab](https://dmoliveira.github.io/agent-swarm-atlas/bridge.html) · [Scores](https://dmoliveira.github.io/agent-swarm-atlas/bridge/summary.csv) · [Methods](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/bench/BRIDGE.md) · [Check](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/tests/check_bridge.py) · [Related paper](https://arxiv.org/abs/2610.04053)

**Tools** · A2A 1.0 JSON-RPC, JavaScript SDK 1.3.0, Python SDK 1.4.1

**Result** · With one endpoint change, refresh after explicit rejection delivered 528 of 528 tickets. Refresh every fourth ticket missed 72 at the same 660 requests.

**Lesson** · Use a refusal signal only when it guarantees the worker never started.

**Limit** · The local server refused stale requests before dispatch. An ambiguous timeout is different.

**Next test** · Run the lost-receipt study before applying this policy to writes.

Check with `python3 tests/check_bridge.py`.

## Do more tool slots change the best policy?

**Simulation** · [Lab](https://dmoliveira.github.io/agent-swarm-atlas/capacity.html) · [Scores](https://dmoliveira.github.io/agent-swarm-atlas/capacity/summary.csv) · [Methods](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/bench/CAPACITY.md) · [Check](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/tests/check_capacity.py) · [Related paper](https://arxiv.org/abs/2610.40293)

**Tools** · Python scheduler, TraceLab wait blocks

**Result** · With two slots and one restart turn, protection met 535 of 864 deadlines versus 497 for adaptive scheduling. Adaptive reduced p95 flow by three rounds.

**Lesson** · Report tail delay and deadline hits separately. One can improve while the other deteriorates.

**Limit** · Replayed wait blocks and simulated slots do not measure service throughput.

**Next test** · Sweep the slot limit and restart penalty together.

Check with `python3 tests/check_capacity.py`.

## When should analysis run uninterrupted?

**Simulation** · [Lab](https://dmoliveira.github.io/agent-swarm-atlas/workflows.html) · [Scores](https://dmoliveira.github.io/agent-swarm-atlas/workflows/summary.csv) · [Methods](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/bench/WORKFLOWS.md) · [Check](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/tests/check_workflows.py) · [Related paper](https://arxiv.org/abs/2606.30560)

**Tools** · Python scheduler, TraceLab timing counts

**Result** · With a one-turn restart, protection saved 1,179 setup turns and gained 138 deadlines net. Free restarts reversed the effect to eight fewer deadlines.

**Lesson** · Measure the cost of resuming work before choosing preemption.

**Limit** · Wait counts came from traces. Joins and deadlines were simulated.

**Next test** · Compare bursty waits with evenly distributed delays at equal total wait.

Check with `python3 tests/check_workflows.py`.

## Which deadlines deserve scarce capacity?

**Simulation** · [Lab](https://dmoliveira.github.io/agent-swarm-atlas/value.html) · [Scores](https://dmoliveira.github.io/agent-swarm-atlas/value/summary.csv) · [Methods](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/bench/VALUE.md) · [Check](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/tests/check_value.py) · [Related paper](https://arxiv.org/abs/2610.37230)

**Tools** · Python scheduler, weighted deadline scoring

**Result** · Under bursty arrivals, low forecasts and reduced capacity, correcting estimates gained 19 high-value deadlines and lost 27 standard ones. The score changed by +30.58 at 4× weight and −7.17 at equal weight.

**Lesson** · Choose the business weights before comparing policies.

**Limit** · The score measures assumed utility. It is not revenue.

**Next test** · Sweep late credit and check whether the ranking reverses.

Check with `python3 tests/check_value.py`.

## Does switching policies during a burst help?

**Simulation** · [Lab](https://dmoliveira.github.io/agent-swarm-atlas/dispatch.html) · [Scores](https://dmoliveira.github.io/agent-swarm-atlas/dispatch/summary.csv) · [Methods](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/bench/DISPATCH.md) · [Check](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/tests/check_dispatch.py) · [Related paper](https://arxiv.org/abs/2612.33869)

**Tools** · Python scheduler, changing byte budgets

**Result** · During a burst and capacity dip, reachable deadlines in deadline order met 1,272 of 1,512 deadlines versus 1,222 for switching. The switch gained three and lost 53.

**Lesson** · Keep a fixed baseline and inspect which tickets lose service.

**Limit** · Synthetic capacity changes occur on a fixed schedule.

**Next test** · Vary the trigger window and track the longest wait.

Check with `python3 tests/check_dispatch.py`.

## How much work should enter a shared queue?

**Simulation** · [Lab](https://dmoliveira.github.io/agent-swarm-atlas/queues.html) · [Scores](https://dmoliveira.github.io/agent-swarm-atlas/queues/summary.csv) · [Methods](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/bench/QUEUES.md) · [Check](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/tests/check_queues.py) · [Related paper](https://arxiv.org/abs/2610.06597)

**Tools** · Python queue simulator, byte-limited service

**Result** · At 48 bytes per round with arrivals every two rounds, a one-round queue met 495 of 504 deadlines versus 283 with eager admission. P95 slowdown rose from 7× to 9×.

**Lesson** · Bound admission, then check whether the slowest jobs pay for the improvement.

**Limit** · Slowdown is relative to solo service. A round is not a second.

**Next test** · Repeat at 24 bytes before adopting the same queue bound.

Check with `python3 tests/check_queues.py`.

## When is an immediate backup worth its bytes?

**Simulation** · [Lab](https://dmoliveira.github.io/agent-swarm-atlas/recovery.html) · [Scores](https://dmoliveira.github.io/agent-swarm-atlas/recovery/summary.csv) · [Methods](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/bench/RECOVERY.md) · [Check](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/tests/check_recovery.py) · [Related paper](https://arxiv.org/abs/2609.37017)

**Tools** · Python message simulator, acknowledgements

**Result** · At ten rounds with a 128-byte cap and one outage, immediate duplication confirmed 210 updates versus 168 on timeout. At fourteen rounds both confirmed 210, using 14,700 versus 9,492 bytes.

**Lesson** · Set the receipt deadline first. Late backups can save traffic when time allows.

**Limit** · One worker outage and fixed message sizes.

**Next test** · Check delivery and confirmation separately at six rounds.

Check with `python3 tests/check_recovery.py`.

## Does redundant communication pay off?

**Simulation** · [Lab](https://dmoliveira.github.io/agent-swarm-atlas/topology.html) · [Scores](https://dmoliveira.github.io/agent-swarm-atlas/topology/summary.csv) · [Methods](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/bench/TOPOLOGY.md) · [Check](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/tests/check_topology.py) · [Related paper](https://arxiv.org/abs/2610.15459)

**Tools** · Python graph simulation, seven workers

**Result** · At five rounds with one worker offline, flooding delivered 210 of 210 updates in 798 transmissions. The fixed path delivered 168 in 364.

**Lesson** · Count traffic alongside reachability. Redundancy needs enough time to help.

**Limit** · A single update travels over simulated links. No model reasoning was scored.

**Next test** · Try the three-round deadline before adding redundant paths.

Check with `python3 tests/check_topology.py`.

## Should voting stop once the lead is unbeatable?

**Replay** · [Lab](https://dmoliveira.github.io/agent-swarm-atlas/adaptive.html) · [Scores](https://dmoliveira.github.io/agent-swarm-atlas/adaptive/summary.csv) · [Methods](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/bench/ROUTING.md) · [Check](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/tests/check_routing.py) · [Related paper](https://arxiv.org/abs/2608.25992)

**Tools** · Python, archived Qwen replies, SQLite probes

**Result** · Early locking reduced calls from 96 to 85 without changing any of 24 selections. Ten of the 11 early winners failed.

**Lesson** · Separate certainty about the vote from correctness of the answer.

**Limit** · Saved samples estimate calls. They cannot establish live latency savings.

**Next test** · Try a stricter independent probe and count passing replies skipped.

Check with `python3 tests/check_routing.py`.

## Do roles or methods improve SQL answers?

**Model trial** · [Lab](https://dmoliveira.github.io/agent-swarm-atlas/diversity.html) · [Scores](https://dmoliveira.github.io/agent-swarm-atlas/diversity/summary.csv) · [Methods](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/bench/DIVERSITY.md) · [Check](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/tests/check_diversity.py)

**Tools** · Qwen2.5 Coder 1.5B, llama.cpp, SQLite

**Result** · Plain voting passed 2 of 24 attempts and roles passed one. Different methods produced valid candidates in three attempts. Voting selected none and verification selected one.

**Lesson** · Log rejected candidates so generation failures can be separated from selection failures.

**Limit** · Eight familiar tickets with three attempts each. The verification step uses recorded replies.

**Next test** · Repeat on unseen tickets with a fixed token budget.

Check with `python3 tests/check_diversity.py`.

## Did the runtime change the answer?

**Model trial** · [Lab](https://dmoliveira.github.io/agent-swarm-atlas/frameworks.html) · [Scores](https://dmoliveira.github.io/agent-swarm-atlas/experiments/race-audit.csv) · [Methods](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/bench/SQL.md) · [Check](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/tests/check_repairs.py)

**Tools** · Direct Python, LangGraph 1.3.6, LlamaIndex Workflows 2.26.1, Qwen2.5 Coder 1.5B

**Result** · Each runtime passed 1 of 24 attempts at width one and 2 of 24 at width four. All four-worker arms spent extra turns on 24 attempts.

**Lesson** · Compare runtime overhead at matched worker counts and record extra calls.

**Limit** · The same small SQL workload and local model cannot rank frameworks generally.

**Next test** · Repeat with realistic tools, remote waits and a higher pass rate.

Check with `python3 tests/check_repairs.py`.

## Can an extra test change the verdict?

**Model trial** · [Lab](https://dmoliveira.github.io/agent-swarm-atlas/repairs.html) · [Scores](https://dmoliveira.github.io/agent-swarm-atlas/experiments/models-audit.csv) · [Methods](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/bench/SQL.md) · [Check](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/tests/check_repairs.py)

**Tools** · llama.cpp, Qwen2.5 Coder 1.5B and 3B, SQLite

**Result** · Adding an out-of-order receipt fixture reduced the 3B score from 5 to 3 passes in 24 attempts. The 1.5B result stayed at 1 of 24.

**Lesson** · Retain both scoring versions and the failed query. Test ordering explicitly.

**Limit** · The audit fixture was designed after seeing replies. It is exploratory.

**Next test** · Freeze new fixtures before generating the next batch.

Check with `python3 tests/check_repairs.py`.

## Do more votes justify the token cost?

**Model trial** · [Lab](https://dmoliveira.github.io/agent-swarm-atlas/benchmark.html) · [Scores](https://dmoliveira.github.io/agent-swarm-atlas/runs/summary.csv) · [Methods](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/bench/README.md) · [Check](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/tests/validate.py)

**Tools** · llama.cpp, Python fixtures, local inference

**Result** · In the local suite, solo and 16-way voting each passed 3 of 18 attempts. Tokens rose from 3,039 to 48,624. Voting gained two passes and lost two.

**Lesson** · Show paired wins and losses. An unchanged total can hide different failures.

**Limit** · Six tasks repeated three times. Wall times depend on the local machine.

**Next test** · Rerun the same prompts at a fixed total token budget.

Check with `python3 tests/validate.py`.

## Keeping the handbook current

Edit [the reviewed entries](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/bench/handbook.psv), then run `python3 scripts/handbook.py` and `python3 scripts/handbook.py --check`. Keep the comparator, denominator, evidence type, limits and next test together. Record corrections in [the changelog](https://github.com/dmoliveira/agent-swarm-atlas/blob/main/CHANGELOG.md).
