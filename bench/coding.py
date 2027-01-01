"""Two-function coding fixtures. Model output is parsed as data, never executed."""

import ast
import itertools
import json
import operator
import random
import sys
import tempfile
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from run import workspace

OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Mod: operator.mod,
    ast.FloorDiv: operator.floordiv,
    ast.Gt: operator.gt,
    ast.Lt: operator.lt,
    ast.Eq: operator.eq,
}


def interpret(n, x):
    if isinstance(n, ast.Name) and n.id == "x":
        return x
    if isinstance(n, ast.Constant) and type(n.value) is int and abs(n.value) <= 100:
        return n.value
    if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub):
        return -interpret(n.operand, x)
    if (
        isinstance(n, ast.BinOp)
        and isinstance(n.op, ast.Pow)
        and isinstance(n.left, ast.Name)
        and n.left.id == "x"
        and isinstance(n.right, ast.Constant)
        and n.right.value == 2
    ):
        return x * x
    if isinstance(n, ast.BinOp) and type(n.op) in OPS:
        return OPS[type(n.op)](interpret(n.left, x), interpret(n.right, x))
    if isinstance(n, ast.Compare) and len(n.ops) == 1 and type(n.ops[0]) in OPS:
        return OPS[type(n.ops[0])](interpret(n.left, x), interpret(n.comparators[0], x))
    if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and not n.keywords:
        return {"abs": abs, "min": min, "max": max}[n.func.id](
            *(interpret(a, x) for a in n.args)
        )
    raise ValueError("unsupported expression")


def check(expr, fn):
    try:
        tree = ast.parse(expr.strip(), mode="eval")
        if len(list(ast.walk(tree))) > 30:
            return False
        return all(interpret(tree.body, x) == fn(x) for x in range(-9, 10))
    except (ArithmeticError, TypeError, ValueError, SyntaxError, KeyError):
        return False


tasks = [
    ("scale", ("double x", lambda x: x * 2), ("triple x", lambda x: x * 3)),
    ("shift", ("add 5 to x", lambda x: x + 5), ("subtract 4 from x", lambda x: x - 4)),
    ("shape", ("absolute value of x", abs), ("square x", lambda x: x * x)),
    (
        "range",
        ("larger of x and 3", lambda x: max(x, 3)),
        ("smaller of x and 5", lambda x: min(x, 5)),
    ),
    (
        "offset",
        ("twice x plus 1", lambda x: x * 2 + 1),
        ("triple x minus 2", lambda x: 3 * x - 2),
    ),
    (
        "fold",
        ("absolute value of x minus 2, subtract before abs", lambda x: abs(x - 2)),
        ("integer floor of x divided by 3", lambda x: x // 3),
    ),
]


def run(job, root):
    i, repeat, arm = job
    name, *parts = tasks[i]
    shared = i >= 3
    start = time.perf_counter()

    def worker(j, prior=""):
        prompt = (
            "Python. Return ONLY the expression for "
            + parts[j][0]
            + ". Use x. No markdown. Example: x + 2. "
            + prior
            if j >= 0
            else "Python. Write TWO expressions separated by ; and nothing else. First: "
            + parts[0][0]
            + ". Second: "
            + parts[1][0]
            + ". Example: x+1;x-1"
        )
        if "--neutral" in sys.argv:
            prompt = prompt.replace(" Example: x + 2.", "").replace(
                " Example: x+1;x-1", ""
            )
        seed = 510 + j + 10 * repeat + i * 100
        body = {
            "model": "coder",
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": 32 if j < 0 else 16,
            "temperature": 0.3,
            "seed": seed,
            "stop": ["\n"],
            "cache_prompt": False,
        }
        req = urllib.request.Request(
            "http://127.0.0.1:18471/v1/chat/completions",
            json.dumps(body).encode(),
            {"Content-Type": "application/json"},
        )
        t = time.perf_counter()
        try:
            with urllib.request.urlopen(req, timeout=max(0.1, 30 - (t - start))) as res:
                data = json.load(res)
            u = data["usage"]
            return {
                "prompt": prompt,
                "seed": seed,
                "reply": data["choices"][0]["message"]["content"],
                "input": u["prompt_tokens"],
                "output": u["completion_tokens"],
                "ms": round(1000 * (time.perf_counter() - t), 2),
            }
        except (OSError, ValueError, KeyError, IndexError, TypeError) as ex:
            return {
                "prompt": prompt,
                "seed": seed,
                "reply": "",
                "input": 0,
                "output": 0,
                "error": type(ex).__name__,
            }

    if arm == "solo":
        trace = [worker(-1)]
        answers = (trace[0]["reply"].split(";") + [""])[:2]
    else:
        if arm == "peers":
            with ThreadPoolExecutor(2) as pool:
                trace = list(pool.map(worker, [0, 1]))
        else:
            helper = worker(0)
            trace = [
                helper,
                worker(
                    1,
                    "You are lead. The helper wrote "
                    + helper["reply"]
                    + " for a different function. Return only your own expression.",
                ),
            ]
        answers = [a["reply"] for a in trace]
    # Build one patch per function in isolated worktrees. Merge by function ID.
    merged = {}
    for j, expr in enumerate(answers):
        filename = "pair.json" if shared else f"part{j}.json"
        path = root / str(j) / filename
        path.write_text(json.dumps({str(j): expr}))
        merged.setdefault(filename, {}).update(json.loads(path.read_text()))
    tests = []
    for filename, patch in merged.items():
        path = root / "base" / filename
        path.write_text(json.dumps(patch))
        for k, expr in json.loads(path.read_text()).items():
            tests.append(check(expr, parts[int(k)][1]))
    elapsed = time.perf_counter() - start
    tokens = sum(d["input"] + d["output"] for d in trace)
    result = (
        "request"
        if any("error" in d for d in trace)
        else "timeout"
        if elapsed > 30
        else "tokens"
        if tokens > 512
        else "pass"
        if all(tests)
        else "wrong"
    )
    return {
        "task": name,
        "layout": "shared" if shared else "separate",
        "repeat": repeat,
        "arm": arm,
        "workers": len(trace),
        "tokens": tokens,
        "turns": len(trace),
        "trace": trace,
        "passed_functions": sum(tests),
        "writes": 2,
        "overlap": shared and len(trace) > 1,
        "retries": 0,
        "seconds": round(elapsed, 6),
        "outcome": result,
    }


if __name__ == "__main__":
    jobs = list(itertools.product(range(6), range(3), ["solo", "peers", "lead"]))
    random.Random(2027).shuffle(jobs)
    with tempfile.TemporaryDirectory() as folder, open(sys.argv[1], "x") as f:
        root = Path(folder)
        workspace(root)
        for j in jobs:
            print(json.dumps(run(j, root)), file=f, flush=True)
