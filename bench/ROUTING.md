# Adaptive orchestration · replay protocol

This experiment reuses existing replies. It estimates model calls and input and output token volume under a sequential schedule. It cannot measure a live latency improvement or recover how a model might respond to feedback. A retry here is an independently seeded sample. The eight synthetic SQL issues are known. Their 24 final input databases are new, shared across tickets, separate from the selection probes and fixed before replay. Require an exact match to the expected ordered rows on all 24 databases. Each ticket has three attempts, so the evaluation denominator is 24 attempts, not 576 independent queries.

## Frozen comparisons

- Anchor the main comparison on the four plain 1.5B workers from the [v3.2 batches](../docs/diversity/batches.jsonl). Keep the recorded seed order. Compare the first worker alone, the archived [3B reply](../docs/experiments/model3.jsonl), all four voting and an early vote that stops when the lead exceeds the remaining worker count. Group identical ordered sample outputs and break ties by earliest response. Ignore invalid outputs unless all are invalid, then return the first.
- Start the adaptive policies with the first plain worker. Retry continues through the other three plain workers. Escalate requests the larger model. Recruit calls up to four workers with different solving instructions. Hybrid tries those four before escalating. Full runs the same six replies as hybrid without stopping. Pick the first candidate reaching the threshold. If none qualifies, or in full, return the earliest candidate with the largest number of passed probes.
- Primary rule is 3/3 original probes. Also test a permissive 2/3 and a 4/4 version adding a same-day duplicate example motivated by the previous audit. This is a targeted follow-up. It does not independently validate the choice of probes. Rotate the four method positions through all four cyclic orders to examine order sensitivity. Do not select the best rotation as the headline.
- Charge each requested reply's input and output tokens and count every call. Count sample executions for voting separately from labeled probe queries. Include rejected work. Compare policies by full passes, distinct tickets solved, matched gains and losses, calls, early stops, incorrect early stops and cost per pass. Flag extra turns at equal or better binary scores, including failure ties. Compare locked voting with full voting and hybrid with full on the same attempts. Test that no final labels enter routing and that irrevocable voting always preserves the winner.
- The large reply and method workers use the same prompts and seeds as archived. Candidate overlap means these are dependent comparisons. Fixed scripts do not learn to route. All data is local, with no new model requests or measured dollar charges.

## Motivation

[ProgRouter](https://arxiv.org/abs/2608.25992) studies progress-aware model choices. [EMS](https://arxiv.org/abs/2604.02863) studies stopping when a vote is decided. [FrugalGPT](https://arxiv.org/abs/2305.05176) studies cost-aware model cascades. Our deterministic policies test related ideas in a small SQL setting. They do not reproduce those papers.

## What changed

The [frozen design](https://github.com/dmoliveira/agent-swarm-atlas/tree/02eca81/bench) precedes scoring. Results below use the original worker order. Each attempt is evaluated against all 24 final databases. A pass represents one successful attempt.

| Policy | Passed / 24 | Tickets / 8 | Calls | 3B calls | Tokens | Wrong stops / early stops | Failures with a skipped pass |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Solo 1.5B | 1 | 1 | 24 | 0 | 7,150 | — | 0 |
| Solo 3B | 3 | 1 | 24 | 24 | 7,194 | — | 0 |
| Vote | 2 | 1 | 96 | 0 | 28,733 | — | 0 |
| Lock vote | 2 | 1 | 85 | 0 | 25,537 | 10 / 11 | 0 |
| Retry 3/3 | 2 | 1 | 90 | 0 | 26,843 | 1 / 3 | 0 |
| Escalate 3/3 | 3 | 1 | 47 | 23 | 14,036 | 0 / 1 | 0 |
| Recruit 3/3 | 2 | 2 | 110 | 0 | 34,809 | 2 / 4 | 1 |
| Hybrid 3/3 | 2 | 2 | 130 | 20 | 40,794 | 2 / 4 | 2 |
| All six, three checks | 2 | 2 | 144 | 24 | 45,227 | — | 0 |
| Hybrid 4/4 | 4 | 2 | 133 | 21 | 41,764 | 0 / 3 | 0 |

- **Settled votes.** The margin rule saved 11.5% of calls and 11.1% of tokens. When the lead is larger than the remaining electorate, no completion can tie or beat that group. Its earliest member is fixed. This guarantee concerns selection only. Ten early winners failed, and none of those skipped workers could supply a passing reply.
- **Escalation.** Solo 3B and strict escalation passed the same three attempts. At 2/3, escalation saved three more calls but lost two passes. Both were false stops with a passing 3B response available. The 3/3 policy used 7,150 small tokens to save 308 large tokens versus solo 3B. Ignoring verification costs, its break-even rate is about 23.2 small-token units per large token. This calculation assumes linear prices for both input and output.
- **Recruitment.** Hybrid at 3/3 exchanged one win for one loss against voting. It used more calls for an equal or better binary result on 20 attempts, including failures. Running all six cost 14 extra calls with exactly the same choices. When all checks must pass, no later reply can exceed the score of the first accepted reply. A later passing candidate may still lose the tie.
- **Order and test sensitivity.** In cyclic order, hybrid at 3/3 passed 2, 3, 2 and 2 attempts. At 4/4 it passed 4 in every rotation. Both added passes in the original order were on repeat sales. The extra probe distinguishes two purchases on one day from purchases on two days. It also raises the total number of verification queries from 390 to 532. The next test should freeze the gate before collecting unrelated tasks with different errors.

## Reproduce without model access

Run from the repository root with Python 3.12. The report reads the two archived reply files and validates the frozen protocol. Rebuilding the paired efficiency report additionally requires a local copy of the host evaluator.

```sh
python3 tests/check_routing.py
python3 bench/routing_report.py
# Optional, using the same evaluator as previous Atlas comparisons
python3 bench/routing_report.py --tool /path/to/evaluate_efficiency.py
```

The [summary](../docs/adaptive/summary.csv) has 46 configurations. The [decision file](../docs/adaptive/routes.json) has 1,104 paths indexed by policy, gate, rotation and zero-based attempt. Worker names p0–p3 are plain, m0–m3 use different methods and big is 3B. Input and output counts include rejected replies on the path. Early stops exclude acceptance on the last call. The offline audit computes all candidate grades, including skipped replies, to identify missed opportunities. Selection sees only the sample or the active probes. A skipped pass means a failed selection had a correct candidate later in that policy’s queue. It does not imply running the complete queue would have selected it.

The [paired report](../docs/adaptive/efficiency.json) uses the primary settings, with the candidate policy before the slash and the reference after it. The evaluator flags additional turns or tokens as well as regressions. Its pass/fail labels describe the comparison, independently of the SQL grades.
