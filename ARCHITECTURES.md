# 🧭 Architecture evidence map

[Atlas](README.md) · [Software additions](ADDITIONS.md) · [Evidence CSV](architecture-map.csv) · [Design playbook](TECHNIQUES.md)

[Open the architecture guide](https://dmoliveira.github.io/agent-swarm-atlas/guide.html) to choose an initial design, inspect the evidence and edit the handoffs. The [route definitions](docs/guide.json) include a control to try and a limit for every design.

[Compare bounded tool concurrency](https://dmoliveira.github.io/agent-swarm-atlas/capacity.html#sweep) before deciding how long a worker should keep an analysis slot. A tool needs a separate permit from launch until return. Changing that limit alone changed the best deadline count and which rule attained it. [Study design and matched results](bench/CAPACITY.md).

**Start with the decision.** If two agents disagree, try independent votes before paying for debate. If work depends on new evidence, compare a blackboard with a fixed graph. If runs fail mid-task, measure recovery before adding workers.

[Follow a JavaScript client to a Python agent](https://dmoliveira.github.io/agent-swarm-atlas/bridge.html). Discovery tells a client where to send a message. The coordinator still decides who should act. The [A2A study](bench/BRIDGE.md) measures discovery overhead, stale addresses, missed tickets and extra sends.

[Trace a handoff](https://dmoliveira.github.io/agent-swarm-atlas/topology.html) across a hub, hierarchy, ring, mesh or shared board. The [simulation report](bench/TOPOLOGY.md) separates delivery from keeping the right version.

[Trace a race between workers](https://dmoliveira.github.io/agent-swarm-atlas/crash.html). Compare a local claim, a recoverable pending record and a receiver key. The [study](bench/CRASH.md) distinguishes lost writes, repeated effects and absent confirmations.

[Inspect a missing receipt](https://dmoliveira.github.io/agent-swarm-atlas/receipts.html). The [ledger experiment](bench/RECEIPTS.md) compares repeating a request, reading the operation record and enforcing a stable key at the write.

[Replay a backup route](https://dmoliveira.github.io/agent-swarm-atlas/recovery.html) to compare hedged sends, timeouts and message formats. The [matched study](bench/RECOVERY.md) tracks delivery, receipts and receiver decisions separately.

[Schedule competing handoffs](https://dmoliveira.github.io/agent-swarm-atlas/queues.html) with shared capacity. The [queue study](bench/QUEUES.md) separates waiting before admission from waiting in service order.

[Change capacity mid-run](https://dmoliveira.github.io/agent-swarm-atlas/dispatch.html) to see how switching priorities affects deadlines and long waits. Compare the [simulation findings](bench/DISPATCH.md) with [five scheduling papers](https://dmoliveira.github.io/agent-swarm-atlas/results.html?lab=dispatch#research).

[Give late work a value](https://dmoliveira.github.io/agent-swarm-atlas/value.html) and compare eight scheduling rules on jobs of uncertain length. The [matched study](bench/VALUE.md) counts missed deadlines in each class. [Review the five related papers and their follow-up questions](https://dmoliveira.github.io/agent-swarm-atlas/results.html?lab=value&view=table#research).

[Trace two branches to their join](https://dmoliveira.github.io/agent-swarm-atlas/workflows.html#trace) while tool delays and analysis compete for time. The [workflow study](bench/WORKFLOWS.md) charges for restoring interrupted work and tests what the scheduler can learn from calls still running. [Compare five related papers](https://dmoliveira.github.io/agent-swarm-atlas/results.html?lab=workflows&view=table#research).

Each entry links a paper, code and a local demonstration. **Author code** identifies the researchers’ implementation. Other labels explain the distance between the software and the paper. Several reference repositories predate 2026. The [software table](ADDITIONS.md) applies the 2026 activity filter separately.

Run `python3 patterns.py` for all 18 examples or `python3 patterns.py 6` for one. The standard-library examples use scripted values to isolate a decision. The output below was captured locally. Research results are author-reported, with no independent benchmark replication.

| # | Technique | Paper | GitHub | Demo |
|---|---|---|---|---|
| 1 | [Consensus voting](#pattern-1) | [Debate or Vote](https://arxiv.org/abs/2508.17536) | [deeplearning-wisc/debate-or-vote](https://github.com/deeplearning-wisc/debate-or-vote) | [Python](patterns.py#L8) |
| 2 | [Multi-agent debate](#pattern-2) | [Improving Factuality and Reasoning in Language Models through Multiagent Debate](https://arxiv.org/abs/2305.14325) | [composable-models/llm_multiagent_debate](https://github.com/composable-models/llm_multiagent_debate) | [Python](patterns.py#L15) |
| 3 | [Mixture of Agents](#pattern-3) | [Mixture-of-Agents Enhances Large Language Model Capabilities](https://arxiv.org/abs/2406.04692) | [togethercomputer/MoA](https://github.com/togethercomputer/MoA) | [Python](patterns.py#L23) |
| 4 | [Blackboard](#pattern-4) | [Exploring Advanced LLM Multi-Agent Systems Based on Blackboard Architecture](https://arxiv.org/abs/2507.01701) | [whiteducksoftware/flock](https://github.com/whiteducksoftware/flock) | [Python](patterns.py#L30) |
| 5 | [Stigmergy](#pattern-5) | [SwarmWorld](https://arxiv.org/abs/2608.26081) | [opinionated-systems/markspace](https://github.com/opinionated-systems/markspace) | [Python](patterns.py#L44) |
| 6 | [Market allocation](#pattern-6) | [Agora](https://arxiv.org/abs/2607.09600) | [MartinBraquet/task-allocation-auctions](https://github.com/MartinBraquet/task-allocation-auctions) | [Python](patterns.py#L53) |
| 7 | [Contract Net](#pattern-7) | [Smith, The Contract Net Protocol](https://ieeexplore.ieee.org/document/1675516) | [jason-lang/jason](https://github.com/jason-lang/jason) | [Python](patterns.py#L61) |
| 8 | [Evolutionary search](#pattern-8) | [AlphaEvolve](https://arxiv.org/abs/2506.13131) | [algorithmicsuperintelligence/openevolve](https://github.com/algorithmicsuperintelligence/openevolve) | [Python](patterns.py#L69) |
| 9 | [Recursive delegation](#pattern-9) | [Recursive Language Models](https://arxiv.org/abs/2512.24601) | [alexzhang13/rlm](https://github.com/alexzhang13/rlm) | [Python](patterns.py#L80) |
| 10 | [Actor model](#pattern-10) | [A Universal Modular ACTOR Formalism for Artificial Intelligence](https://ijcai.org/proceedings/1973/31) | [ray-project/ray](https://github.com/ray-project/ray) | [Python](patterns.py#L91) |
| 11 | [Publish and subscribe](#pattern-11) | [The Many Faces of Publish/Subscribe](https://doi.org/10.1145/857076.857078) | [nats-io/nats.py](https://github.com/nats-io/nats.py) | [Python](patterns.py#L100) |
| 12 | [Collective memory](#pattern-12) | [MIRIX](https://arxiv.org/abs/2507.07957) | [Mirix-AI/MIRIX](https://github.com/Mirix-AI/MIRIX) | [Python](patterns.py#L107) |
| 13 | [Adversarial review](#pattern-13) | [ChatEval](https://arxiv.org/abs/2308.07201) | [thunlp/ChatEval](https://github.com/thunlp/ChatEval) | [Python](patterns.py#L118) |
| 14 | [Tournament selection](#pattern-14) | [Aspect-wise Pairwise Tournaments for Test-Time Selection](https://arxiv.org/abs/2611.08640) | [yuchenlin/LLM-Blender](https://github.com/yuchenlin/LLM-Blender) | [Python](patterns.py#L125) |
| 15 | [Dynamic topology](#pattern-15) | [Language Agents as Optimizable Graphs](https://arxiv.org/abs/2402.16823) | [metauto-ai/GPTSwarm](https://github.com/metauto-ai/GPTSwarm) | [Python](patterns.py#L136) |
| 16 | [Speculative execution](#pattern-16) | [Parallelizing Tool Execution and LLM Generation for Low-Latency Agent Serving](https://arxiv.org/abs/2603.18897v4) | [ray-project/ray](https://github.com/ray-project/ray) | [Python](patterns.py#L143) |
| 17 | [Durable execution](#pattern-17) | [Serverless Workflows with Durable Functions and Netherite](https://arxiv.org/abs/2103.00033) | [microsoft/durabletask-python](https://github.com/microsoft/durabletask-python) | [Python](patterns.py#L158) |
| 18 | [Multi-agent reinforcement learning](#pattern-18) | [The Surprising Effectiveness of PPO in Cooperative, Multi-Agent Games](https://arxiv.org/abs/2103.01955) | [marlbenchmark/on-policy](https://github.com/marlbenchmark/on-policy) | [Python](patterns.py#L176) |

<a name="pattern-1"></a>
## 1. Consensus voting

Collect independent answers before sharing them. Keep the plurality winner or abstain on a tie.

**Evidence** · [Debate or Vote](https://arxiv.org/abs/2508.17536) · [Author code](https://github.com/deeplearning-wisc/debate-or-vote) · [Upstream guide or example](https://github.com/deeplearning-wisc/debate-or-vote/blob/82c929ea773d534cfb3fb0ddc4b7d14d245ab549/README.md)

On seven NLP benchmarks, voting accounted for much of the debate gain. MassGen adds revision and voting. Measure how often the majority repeats one shared error.

**Try it** · [Demo 1](patterns.py#L8) · Compare one answer with three independent votes at equal cost.

```text
01 vote | ['A', 'B', 'B'] -> B. If A is correct the majority still loses.
```

<a name="pattern-2"></a>
## 2. Multi-agent debate

Show peers each answer and ask for a correction with supporting evidence.

**Evidence** · [Improving Factuality and Reasoning in Language Models through Multiagent Debate](https://arxiv.org/abs/2305.14325) · [Author code](https://github.com/composable-models/llm_multiagent_debate) · [Upstream guide or example](https://github.com/composable-models/llm_multiagent_debate/blob/9846749350eb917ae5bfaaff4c645fc705b8d3af/README.md)

Du and colleagues report gains on reasoning and factual tasks. The voting study above shows why a single-agent comparison alone cannot isolate discussion.

**Try it** · [Demo 2](patterns.py#L15) · Log wrong-to-right and right-to-wrong changes after each round.

```text
02 debate | [17, 19] -> peers check 3 * 6 -> [18, 18]
```

<a name="pattern-3"></a>
## 3. Mixture of Agents

Feed all first-layer responses into the next layer for synthesis.

**Evidence** · [Mixture-of-Agents Enhances Large Language Model Capabilities](https://arxiv.org/abs/2406.04692) · [Author code](https://github.com/togethercomputer/MoA) · [Upstream guide or example](https://github.com/togethercomputer/MoA/blob/1b5cab0f0905d9da821e37322ac6df96ba65e1a7/README.md)

The paper reports 65.1% versus 57.5% for GPT-4 Omni on AlpacaEval 2.0. That 7.6 percentage point gap concerns preference judgments on that benchmark.

**Try it** · [Demo 3](patterns.py#L23) · Compare synthesis to picking the strongest draft. Include every model call.

```text
03 mixture | two proposals -> merged fields ['author', 'date', 'license']
```

<a name="pattern-4"></a>
## 4. Blackboard

Workers post typed facts to a shared board. New facts determine which rule fires next.

**Evidence** · [Exploring Advanced LLM Multi-Agent Systems Based on Blackboard Architecture](https://arxiv.org/abs/2507.01701) · [Related framework](https://github.com/whiteducksoftware/flock) · [Upstream guide or example](https://github.com/whiteducksoftware/flock/blob/0.5.800/README.md)

Han and Zhang report the highest average score among their comparisons with lower token use. Flock provides a way to prototype this pattern. Its own performance needs measurement.

**Try it** · [Demo 4](patterns.py#L30) · Count duplicate work and stop when the board stops changing.

```text
04 board | package enables ['version', 'license']
```

<a name="pattern-5"></a>
## 5. Stigmergy

Agents follow persistent traces left in the environment. Decay old marks to prevent stale coordination.

**Evidence** · [SwarmWorld](https://arxiv.org/abs/2608.26081) · [Related protocol](https://github.com/opinionated-systems/markspace) · [Upstream guide or example](https://github.com/opinionated-systems/markspace/blob/v0.4.0-beta/README.md)

SwarmWorld observed reuse through physical observation in a simulated world. Benefits varied with the time horizon. Software teams may instead leave versioned artifacts.

**Try it** · [Demo 5](patterns.py#L44) · Disable direct messages and compare useful reuse with stale decisions.

```text
05 traces | follow marked route 1, then decay marks to [0.0, 1.0]
```

<a name="pattern-6"></a>
## 6. Market allocation

Choose a solver for each task using bids that account for cost and demonstrated skill.

**Evidence** · [Agora](https://arxiv.org/abs/2607.09600) · [Different auction algorithm](https://github.com/MartinBraquet/task-allocation-auctions) · [Upstream guide or example](https://github.com/MartinBraquet/task-allocation-auctions#demo)

Agora reports improvements over matched baselines on five benchmarks. The linked simulator implements a greedy decentralized auction for spatial tasks. Its outcomes cannot validate Agora.

**Try it** · [Demo 6](patterns.py#L53) · Sweep the price weight and plot accuracy against total spend.

```text
06 auction | quality only -> fast, quality minus cost -> cheap
```

<a name="pattern-7"></a>
## 7. Contract Net

[Alternate bibliographic record](https://api.crossref.org/works/10.1109/TC.1980.1675516)

A manager calls for proposals. Workers can decline. The manager awards a contract and waits for a report.

**Evidence** · [Smith, The Contract Net Protocol](https://ieeexplore.ieee.org/document/1675516) · [Protocol implementation](https://github.com/jason-lang/jason) · [Upstream guide or example](https://github.com/jason-lang/jason/tree/main/examples/contract-net-protocol-er)

Smith specifies a distributed negotiation protocol. Explicit commitments expose missing owners and timeouts. The paper supplies no LLM accuracy estimate.

**Try it** · [Demo 7](patterns.py#L61) · Drop the winning worker, expire the contract and check for duplicate awards.

```text
07 contract | call -> {'a': 7, 'b': 3, 'c': None} -> award b -> b reports completion
```

<a name="pattern-8"></a>
## 8. Evolutionary search

Generate candidate programs, score them with an evaluator and mutate selected parents.

**Evidence** · [AlphaEvolve](https://arxiv.org/abs/2506.13131) · [Independent implementation](https://github.com/algorithmicsuperintelligence/openevolve) · [Upstream guide or example](https://github.com/algorithmicsuperintelligence/openevolve/blob/v0.4.3/README.md)

The AlphaEvolve team reports algorithmic discoveries with automatic verification. OpenEvolve implements a similar search loop independently. Quality depends on what the evaluator can detect.

**Try it** · [Demo 8](patterns.py#L69) · Reserve hidden tests to catch candidates exploiting the score.

```text
08 evolve | select and mutate toward target 4 -> [2, 3, 4]
```

<a name="pattern-9"></a>
## 9. Recursive delegation

A parent decomposes external context and recursively calls models on selected fragments.

**Evidence** · [Recursive Language Models](https://arxiv.org/abs/2512.24601) · [Author code](https://github.com/alexzhang13/rlm) · [Upstream guide or example](https://github.com/alexzhang13/rlm/blob/v0.1.4/README.md)

The authors report processing inputs up to two orders of magnitude beyond model context windows on long-context tasks. Recursive calls can reuse one model. Separate persistent agents are optional.

**Try it** · [Demo 9](patterns.py#L80) · Cap depth, count leaves and compare with flat chunk retrieval.

```text
09 recursive | two nested splits, four leaves -> sum 17
```

<a name="pattern-10"></a>
## 10. Actor model

Send messages to an owner that controls its own state.

**Evidence** · [A Universal Modular ACTOR Formalism for Artificial Intelligence](https://ijcai.org/proceedings/1973/31) · [Modern runtime](https://github.com/ray-project/ray) · [Upstream guide or example](https://docs.ray.io/en/latest/ray-core/actors.html)

The foundational paper defines a computation model. A serial Ray actor can coordinate updates to one task. Async and concurrent actors need separate ordering tests.

**Try it** · [Demo 10](patterns.py#L91) · Send concurrent writes and check the resulting state and delivery order.

```text
10 actor | one owner handles three messages -> state 7
```

<a name="pattern-11"></a>
## 11. Publish and subscribe

[University repository record](https://folia.unifr.ch/global/documents/211422)

A producer publishes a topic. Subscribers decide which events to receive.

**Evidence** · [The Many Faces of Publish/Subscribe](https://doi.org/10.1145/857076.857078) · [Modern client](https://github.com/nats-io/nats.py) · [Upstream guide or example](https://github.com/nats-io/nats.py/blob/v2.17.0/README.md)

The survey explains decoupling across participants, timing and synchronization. Actual delivery and persistence depend on the broker and configuration.

**Try it** · [Demo 11](patterns.py#L100) · Disconnect a subscriber and compare Core NATS with a persistent stream.

```text
11 pubsub | publish ready -> {'editor': ['ready'], 'logger': ['ready']}
```

<a name="pattern-12"></a>
## 12. Collective memory

Use specialist memory components to retain and retrieve evidence beyond a session.

**Evidence** · [MIRIX](https://arxiv.org/abs/2507.07957) · [Project code](https://github.com/Mirix-AI/MIRIX) · [Upstream guide or example](https://github.com/Mirix-AI/MIRIX/blob/df4dacd7f8f5f27404da806c9aadbb5bd3514454/README.md)

MIRIX reports 85.4% on the LOCOMO conversational memory benchmark. This evaluates retrieval and recall. Concurrent writers and conflicting sources need separate testing.

**Try it** · [Demo 12](patterns.py#L107) · Update a fact, start a new session and ask for the current value with provenance.

```text
12 memory | new session reads v2 -> new from reviewer
```

<a name="pattern-13"></a>
## 13. Adversarial review

Give reviewers different perspectives and make objections specific enough to test.

**Evidence** · [ChatEval](https://arxiv.org/abs/2308.07201) · [Author code for evaluator debate](https://github.com/thunlp/ChatEval) · [Upstream guide or example](https://github.com/thunlp/ChatEval#-simple-video-demo)

ChatEval studies alignment with human evaluations through reviewer discussion. The local counterexample test illustrates a stricter review rule. Neither establishes general software correctness.

**Try it** · [Demo 13](patterns.py#L118) · Seed known defects and count missed defects and false rejections.

```text
13 review | square matches doubling at 2, reviewer rejects at 3
```

<a name="pattern-14"></a>
## 14. Tournament selection

Compare candidates in pairs on specified criteria before advancing winners.

**Evidence** · [Aspect-wise Pairwise Tournaments for Test-Time Selection](https://arxiv.org/abs/2611.08640) · [Related pairwise ranker](https://github.com/yuchenlin/LLM-Blender) · [Upstream guide or example](https://github.com/yuchenlin/LLM-Blender/blob/33204d2712944b6b17996f7c079e74cd963ccc7c/README.md)

The APT study reports its largest gains on open-ended tasks against matched alternatives. LLM-Blender offers ranking and fusion. It uses a different selection procedure.

**Try it** · [Demo 14](patterns.py#L125) · Shuffle the bracket and swap answer positions to expose unstable winners.

```text
14 tournament | pairwise knockout -> [['A', 'C'], ['C']]
```

<a name="pattern-15"></a>
## 15. Dynamic topology

Change which agents exchange information. Distinguish learned edges from per-request conditional routing.

**Evidence** · [Language Agents as Optimizable Graphs](https://arxiv.org/abs/2402.16823) · [Author code](https://github.com/metauto-ai/GPTSwarm) · [Upstream guide or example](https://github.com/metauto-ai/GPTSwarm#edge-optimization-example)

GPTSwarm optimizes prompts and graph connectivity. The demo uses a hand-written confidence threshold. It illustrates routing without learning an optimal graph.

**Try it** · [Demo 15](patterns.py#L136) · Freeze prompts and vary edges alone. Track quality and calls per task.

```text
15 topology | low confidence ['draft', 'review', 'editor'], high ['draft', 'editor']
```

<a name="pattern-16"></a>
## 16. Speculative execution

Start a likely read-only tool call while the agent decides what it needs. Validate its arguments before reusing the result.

**Evidence** · [Parallelizing Tool Execution and LLM Generation for Low-Latency Agent Serving](https://arxiv.org/abs/2603.18897v4) · [Related task runtime](https://github.com/ray-project/ray) · [Upstream guide or example](https://docs.ray.io/en/latest/ray-core/api/doc/ray.wait.html)

PASTE v4 reports 28% lower mean task completion time than vLLM under heavy load. The system combines speculative execution with GPU scheduling. This result does not measure Ray.

**Try it** · [Demo 16](patterns.py#L143) · Measure hit rate, wasted calls and p95 latency. Never speculate on irreversible actions.

```text
16 speculate | read-only prefetch, match -> 42, miss -> recompute
```

<a name="pattern-17"></a>
## 17. Durable execution

Record completed steps so execution can resume after interruption.

**Evidence** · [Serverless Workflows with Durable Functions and Netherite](https://arxiv.org/abs/2103.00033) · [Related SDK in same ecosystem](https://github.com/microsoft/durabletask-python) · [Upstream guide or example](https://github.com/microsoft/durabletask-python/blob/v1.14.0/README.md)

The paper evaluates the Netherite backend. The Python SDK and Temporal support durable workflow patterns. No backend throughput result transfers automatically to model calls.

**Try it** · [Demo 17](patterns.py#L158) · Stop between a side effect and its checkpoint. Use an idempotency key to prevent duplicate effects.

```text
17 durable | reopen journal -> pending ['review']
```

<a name="pattern-18"></a>
## 18. Multi-agent reinforcement learning

Learn cooperative policies from shared feedback across episodes.

**Evidence** · [The Surprising Effectiveness of PPO in Cooperative, Multi-Agent Games](https://arxiv.org/abs/2103.01955) · [Author code](https://github.com/marlbenchmark/on-policy) · [Upstream guide or example](https://github.com/marlbenchmark/on-policy/blob/de66d7a4b23fac2513f56f96f73b3f5cb96695ac/README.md)

The MAPPO study found tuned PPO competitive in cooperative games. Our two bandits illustrate shared feedback only. They omit PPO, neural policies and centralized critics.

**Try it** · [Demo 18](patterns.py#L176) · Compare reward across seeds and held-out teammates at equal environment steps.

```text
18 learn | shared reward -> two bandit value tables [[0.0, 0.75], [0.0, 0.75]]
```
