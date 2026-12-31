# 🛠️ Designing a swarm you can evaluate

[Atlas](README.md) · [Evidence and limitations](field-guide.md#what-the-results-establish) · [Runnable examples](try_swarms.py)

Imagine updating a library profile. You need a release date, a license and evidence for a performance claim. A single agent can do all three. Add workers only when the split saves time or improves the result enough to justify extra calls.

## 1. Decide who can finish

| Pattern | Who answers? | How to apply it to the profile | Common failure |
|---|---|---|---|
| Handoff | Last specialist | Triage transfers an unusual license to a reviewer | Two agents keep returning the task |
| Agent as a tool | Calling agent | Editor asks a specialist for a license summary | Editor loses the source link |
| Parallel branches and join | Reducer or editor | Check releases, terms and evidence concurrently | A slow branch stalls publication |
| Supervisor and workers | Supervisor | Create one worker per disputed claim | Recursive delegation exhausts the budget |
| Review loop | Designated author | Reviewer requests one documented correction | Rewrites continue without improving the evidence |

Set a maximum number of transfers, a deadline and one final owner. When a reviewer rejects a claim, require the missing source or a specific contradiction. Route unresolved cases to a person.

## 2. Split by evidence

```mermaid
flowchart LR
    A[Pin repository and version] --> B[Release history]
    A --> C[License at that version]
    A --> D[Paper or test record]
    B --> E[Join by project and version]
    C --> E
    D --> E
    E --> F{Sources agree?}
    F -->|Yes| G[Editor writes profile]
    F -->|No or missing| H[Flag for review]
```

Give each worker a small input and a structured return value. A release worker might return the following observation.

```json
{
  "project": "BUPT-GAMMA/MASFactory",
  "version": "1.0.4",
  "observed": "2026-05-19",
  "source": "https://pypi.org/project/masfactory/1.0.4/",
  "finding": "Package upload",
  "status": "verified"
}
```

A package upload establishes availability. A [paper reporting seven benchmarks](https://arxiv.org/abs/2603.06007) answers a separate question. Record the tested revision if known. Keep the connection uncertain if the paper does not identify it.

## 3. Make retries safe

- Save the task ID, input revision, worker, attempt, deadline and result. Reuse completed branches after a restart.
- Deduplicate results by task and revision. Merge by field in a fixed order so arrival order cannot change the conclusion.
- Put a time limit on each branch. If the license check times out, preserve the other evidence and mark the grant unresolved.
- Give coding agents separate worktrees and one integration owner. Test the combined result after resolving conflicts. Keep publishing credentials with the final owner.
- Cap total tokens, spend, wall time and nesting depth across the team. Reserve enough budget for synthesis.

## 4. Compare against one agent

Run the same frozen tasks with one agent, a handoff team and a parallel team. Hold model, tools, starting context, scoring rubric and total budget constant. Repeat trials and keep failed attempts. Record these fields for every run.

```text
task_id,variant,trial,model,correct,source_errors,turns,tool_calls,input_tokens,output_tokens,cost_usd,elapsed_ms,retries,termination
```

Score factual correctness and evidence coverage separately. Report completion rate, median and p95 elapsed time, cost per successful task and extra turns at equal or better accuracy. Include failed-run spend in total cost. Inspect the slowest traces before increasing concurrency.

**Why measure both behavior and quality?** [OpenCollab](https://arxiv.org/abs/2609.38345) reports 47.2% to 97.2% adherence to the assigned collaboration pattern. That measures whether agents followed the arrangement. Passing the underlying task needs its own score.

## 5. Reproduce the mechanics

Read the [three checks](try_swarms.py) alongside their assertions. The two-worker barrier is especially useful. A sequential runner would leave the first worker waiting until timeout. Remove the barrier in production and use the workflow engine's join. The tests use scripted replies, so a live-model comparison remains a separate experiment.
