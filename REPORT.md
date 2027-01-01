# When do more agents *help?*

In a local Python pilot, one worker and sixteen voters each passed three of eighteen attempts. The voters rescued two failures and lost two successes. Looking only at the total would hide both changes.

[Download the pilot scores ↓](https://dmoliveira.github.io/agent-swarm-atlas/runs/summary.csv)

## What did we compare?

We asked three questions. Do additional workers produce a correct answer that a single worker misses? Can the team recognize it? Does the answer arrive in time, with exactly one intended effect?

Each question needs a different test. For example, [Debate or Vote](https://arxiv.org/html/2508.17536v2) reports 76.91% mean accuracy for voting against 72.05% for a single agent across seven benchmarks with Qwen2.5-7B-Instruct. The [technique comparison](https://dmoliveira.github.io/agent-swarm-atlas/results.html#result-1) shows that five rounds of decentralized debate scored 70.5%. Our small Python pilot used different tasks and models. Its pass counts cannot establish whether that paper replicates.

In the Python SQL replay, two workers returned identical valid rows in 15 of 24 attempts. Nine pairs already missed the visible sample. Of the six pairs that matched it, five selected queries failed a later check. The workers answered independently, so this measures the limits of agreement on one input. It cannot establish what discussion would change. [Inspect the vote audit](https://dmoliveira.github.io/agent-swarm-atlas/selection.html#agreement) · [Compare five debate studies](https://dmoliveira.github.io/agent-swarm-atlas/results.html?lab=selection&view=table#research)

In 24 two-worker Python attempts, the sample vote passed one attempt on the four checks reserved for scoring. Selecting with a known sample answer passed two. A second answer key added no passes. With four workers, voting on both the sample and refund inputs lost one of two passes. The scoring checks depend on which input is reserved for selection. [Replay the comparison](https://dmoliveira.github.io/agent-swarm-atlas/verification.html)

We separate author reports from local model trials, controlled software tests, replays of frozen answers and simulations. Some experiments reuse the same tickets. Adding their sample sizes would count the same work more than once.

[Compare 73 study summaries →](https://dmoliveira.github.io/agent-swarm-atlas/results.html?view=table#research)

## Which tool answers which question?

We catalogued 191 software profiles across 190 repositories. Only a subset took part in local experiments. The directory records the steward, license, usage and separate service costs for each project.

### Generate and grade answers
We used llama.cpp for local inference. In the SQL trials, Qwen2.5 Coder produced queries and SQLite checked their ordered output. A sixth fixture exposed two false passes, lowering the 3B score from 5 to 3 out of 24. The new fixture was written after reviewing the answers. [Compare scoring versions](https://dmoliveira.github.io/agent-swarm-atlas/repairs.html).

### Compare orchestration runtimes
Direct Python, LangGraph 1.3.6 and LlamaIndex Workflows 2.26.1 each passed 1 of 24 attempts with one worker and 2 of 24 with four. Those small counts offer little basis for ranking runtime quality. [Inspect the matched trials](https://dmoliveira.github.io/agent-swarm-atlas/frameworks.html).

### Check delivery and recovery
The JavaScript and Python A2A SDKs exchanged tickets locally. SQLite recorded the writes independently of the sender. This let us check whether a successful reply actually meant one completed write. [Trace a missing reply](https://dmoliveira.github.io/agent-swarm-atlas/receipts.html).

[Browse software and licenses →](https://dmoliveira.github.io/agent-swarm-atlas/#software/table)

## What did extra work buy?

In the local pilot, each strategy saw six tasks three times. Sixteen-way voting used sixteen times the tokens of the solo run. Both passed three attempts. The comparison measures extra work at fixed task count. A fixed token budget could change the outcome.

| Strategy | Passes | Total tokens |
| --- | ---: | ---: |
| Solo | 3/18 | 3,039 |
| Debate | 3/18 | 12,552 |
| 16 voters | 3/18 | 48,624 |

[Explore the pilot](https://dmoliveira.github.io/agent-swarm-atlas/benchmark.html).

### Selection can lose a good answer

In a separate SQL trial with different solving instructions, three of 24 attempts contained a passing candidate. Voting selected none. Verification recovered one. Keeping the rejected answers made this failure visible. [Diversity scores](https://dmoliveira.github.io/agent-swarm-atlas/diversity/summary.csv).

### Retries can hide duplicate work

Blind retries returned receipts for 36 of 42 tickets, but only 12 tickets had exactly one write. In the follow-up, both lookup orders confirmed one write on all 42 tickets when the receiver stored the key with the effect. Looking up last reduced total requests from 96 to 84 but required 18 more sends. [Receipt scores](https://dmoliveira.github.io/agent-swarm-atlas/receipts/scores.csv).

### Faster tails can coexist with more missed deadlines

In a scheduling simulation with two tool slots and a one-turn restart cost, the adaptive policy shortened 95th-percentile flow time by three rounds. It met 497 of 864 deadlines, compared with 535 under protected execution. Rounds are simulated units. [Vary the tool limit](https://dmoliveira.github.io/agent-swarm-atlas/capacity.html#sweep).

[Read all 17 experiment records →](https://dmoliveira.github.io/agent-swarm-atlas/handbook.html#studies)

## How should the next team be tested?

1.  **Start with one worker.** Give the team the same tasks and a declared total budget. Track which attempts improve and which regress.
2.  **Keep every candidate.** If a passing answer existed, test the selector. If none existed, investigate the inputs, tools and generation strategy.
3.  **Test a failure before adding retries.** A stale address can be rejected before execution. A missing receipt can hide a completed write. Check the receiver before resending.
4.  **Count the cost of caution.** In the [four-field replay](https://dmoliveira.github.io/agent-swarm-atlas/remap.html), trusted examples eliminated wrong deliveries by selection, but 1,632 of 2,304 cases were held. Publish the number withheld.

**What remains open?** The next useful comparison would hold total tokens fixed on unseen tasks, rotate the model family and report per-task gains, regressions, latency and cost together. The existing evidence does not identify a universal winning framework.

[Search all 299 entries →](https://dmoliveira.github.io/agent-swarm-atlas/fieldbook.html)
