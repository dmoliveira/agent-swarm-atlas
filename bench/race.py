"""Run a matched, local repair sweep. A trial is one task, repeat, backend and width."""

import argparse
import asyncio
import json
import random
import re
import sys
import time
import urllib.request
from pathlib import Path

from repairs import TASKS, grade, prompt, vote


def generate(job):
    task, seed = job
    return request_sql(args.model, prompt(task), seed)


def request_sql(model, message, seed):
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": message}],
        "max_tokens": 170,
        "temperature": 0.4,
        "seed": seed,
        "cache_prompt": False,
        "stop": [";"],
    }
    start = time.perf_counter()
    req = urllib.request.Request(
        "http://127.0.0.1:18473/v1/chat/completions",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=120) as r:
        data = json.load(r)
    raw = data["choices"][0]["message"]["content"]
    sql = re.sub(
        r"^\s*```(?:sql|sqlite)?\s*|\s*```\s*$", "", raw, flags=re.IGNORECASE
    ).strip()
    usage = data["usage"]
    return {
        "seed": seed,
        "sql": sql,
        "raw": raw,
        "input": usage["prompt_tokens"],
        "output": usage["completion_tokens"],
        "ms": round((time.perf_counter() - start) * 1000, 2),
    }


async def direct(jobs, worker):
    return await asyncio.gather(*(asyncio.to_thread(worker, j) for j in jobs))


async def sweep():
    engines = {"direct": direct}
    if args.frameworks:
        from engines import flow, graph

        engines.update(langgraph=graph, workflows=flow)
    # Compile once and prime the local runtime outside timings.
    for run in engines.values():
        await run([(next(iter(TASKS)), 700)], generate)
    queue = [
        (i, task, name, n)
        for i in range(args.repeats)
        for task in TASKS
        for name in engines
        for n in args.widths
    ]
    random.Random(104).shuffle(queue)
    with args.out.open("x") as f:
        for k, (i, task, name, n) in enumerate(queue):
            jobs = [(task, 1000 + i * 10 + j) for j in range(n)]
            start = time.perf_counter()
            trace = sorted(await engines[name](jobs, generate), key=lambda t: t["seed"])
            assert [x["seed"] for x in trace] == [j[1] for j in jobs]
            selected = vote(trace)
            elapsed = round(time.perf_counter() - start, 6)
            checks = grade(task, trace[selected]["sql"])
            row = {
                "model": args.model,
                "task": task,
                "repeat": i,
                "arm": name,
                "width": n,
                "trace": trace,
                "selected": selected,
                "checks": checks,
                "seconds": elapsed,
                "turns": n,
                "tokens": sum(t["input"] + t["output"] for t in trace),
                "outcome": "pass" if all(checks) else "wrong",
            }
            print(json.dumps(row), file=f, flush=True)
            print(k + 1, len(queue), name, n, task, elapsed, row["outcome"], flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--frameworks", action="store_true")
    parser.add_argument(
        "--widths", type=int, nargs="+", choices=[1, 2, 3, 4], default=[1]
    )
    parser.add_argument("--repeats", type=int, default=3)
    args = parser.parse_args()
    if args.repeats < 1 or len(set(args.widths)) != len(args.widths):
        sys.exit("Use positive repeats and distinct widths")
    asyncio.run(sweep())
