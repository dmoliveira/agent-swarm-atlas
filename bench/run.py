"""Closed-set patch selection. Only the four fixed choices can ever reach disk."""

import argparse
import itertools
import json
import os
import random
import subprocess
import tempfile
import urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from time import perf_counter

# Each pair contains the requested function, two fixed alternatives and expected outputs.
TASKS = [
    (
        "numeric",
        ("absolute", "abs(x)", "-x", [2, 0, 3]),
        ("square", "2*x", "x*x", [4, 0, 9]),
    ),
    (
        "bounds",
        ("positive", "x>=0", "x>0", [False, False, True]),
        ("nonnegative", "x>=0", "x>0", [False, True, True]),
    ),
    (
        "rounding",
        ("halve_floor", "int(x/2)", "x//2", [-2, 0, 1]),
        ("increment", "x-1", "x+1", [-2, 1, 4]),
    ),
    (
        "clamp",
        ("floor_zero", "max(0,x)", "min(0,x)", [0, 0, 3]),
        ("cap_two", "min(2,x)", "max(2,x)", [-2, 0, 2]),
    ),
    (
        "parity",
        ("even", "x%2==1", "x%2==0", [True, True, False]),
        ("odd", "x%2==0", "x%2==1", [False, False, True]),
    ),
    (
        "distance",
        ("distance_from_one", "abs(x-1)", "abs(x+1)", [3, 1, 2]),
        ("distance_from_two", "abs(x+2)", "abs(x-2)", [4, 2, 1]),
    ),
]
VALUES = [-2, 0, 3]
ARMS = {
    "solo": (1, "solo"),
    "peers": (2, "parallel"),
    "lead": (2, "review"),
    "vote4": (4, "parallel"),
    "vote8": (8, "parallel"),
    "vote16": (16, "parallel"),
    "sequence": (2, "sequence"),
    "reflect": (2, "reflect"),
    "debate": (2, "debate"),
    "tournament": (4, "tournament"),
    "mixed": (2, "mixed"),
    "shared": (2, "shared"),
    "persistent": (2, "persistent"),
    "worktrees": (2, "worktrees"),
    "general": (1, "general"),
}


def send(url, model, prompt, seed, timeout):
    body = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.45,
        "seed": seed,
        "max_tokens": 1,
    }
    headers = {"Content-Type": "application/json"}
    if url.startswith("http://127.0.0.1:"):
        body.update(grammar="root ::= [ABCD]", cache_prompt=False)
    else:
        if not url.startswith("https://") or not os.environ.get("ATLAS_PROVIDER_KEY"):
            raise ValueError(
                "Use HTTPS with an explicit ATLAS_PROVIDER_KEY for remote models"
            )
        headers["Authorization"] = "Bearer " + os.environ["ATLAS_PROVIDER_KEY"]
    req = urllib.request.Request(
        url + "/chat/completions", json.dumps(body).encode(), headers
    )
    with urllib.request.urlopen(req, timeout=timeout) as res:
        data = json.load(res)
    u = data["usage"]
    return (
        data["choices"][0]["message"]["content"].strip(),
        u["prompt_tokens"],
        u["completion_tokens"],
    )


def git(path, *args):
    subprocess.run(
        ["git", "-C", path, *args],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.PIPE,
    )


def workspace(root):
    base = root / "base"
    base.mkdir()
    git(base, "init", "-q")
    git(
        base,
        "-c",
        "user.name=Atlas",
        "-c",
        "user.email=atlas@example.org",
        "commit",
        "--allow-empty",
        "-qm",
        "fixture",
    )
    for i in range(2):
        git(base, "worktree", "add", "--detach", "-q", str(root / str(i)))
    return base


def trial(job, args, root):
    idx, rep, arm = job
    size, mode = ARMS[arm]
    name, *parts = TASKS[idx]
    seed = 2027 + rep * 100 + idx
    options = list(itertools.product([1, 2], repeat=2))
    random.Random(seed).shuffle(options)
    values = [-3, 0, 3] if name == "rounding" else VALUES

    def code(letter):
        return [
            f"def {p[0]}(x): return {p[k]}"
            for p, k in zip(parts, options["ABCD".index(letter)])
        ]

    spec = (
        f"Choose the only correct Python pair. Inputs {json.dumps(values, separators=(',', ':'))}. "
        + ", ".join(p[0] + " outputs " + str(p[3]) for p in parts)
        + ".\n"
    )
    spec += "\n".join(k + " " + " / ".join(code(k)) for k in "ABCD")
    log = []
    start = perf_counter()

    def call(i, context=""):
        backend = int(mode == "general" or (mode == "mixed" and i % 2))
        prompt = (
            spec
            + "\n"
            + context
            + " Check both functions. Answer one letter A B C or D."
        )
        t = perf_counter()
        d = {
            "worker": i,
            "model": args.models[backend],
            "seed": seed + i,
            "prompt": prompt,
            "reply": "",
            "input": 0,
            "output": 0,
        }
        try:
            reply, inp, out = send(
                args.urls[backend],
                args.models[backend],
                prompt,
                seed + i,
                max(0.05, args.seconds - (t - start)),
            )
            d.update(reply=reply, input=inp, output=out)
            if reply not in list("ABCD"):
                d["error"] = "invalid choice"
        except (OSError, ValueError, KeyError, IndexError, TypeError) as err:
            d["error"] = type(err).__name__
        d["ms"] = round((perf_counter() - t) * 1000, 3)
        return d

    def stage(ids, context=""):
        with ThreadPoolExecutor(max_workers=16) as pool:
            batch = list(pool.map(lambda i: call(i, context), ids))
        log.extend(batch)
        return [d["reply"] for d in batch if "error" not in d]

    def majority(votes):
        return Counter(votes).most_common(1)[0][0] if votes else None

    if mode in ("sequence", "reflect", "shared", "persistent", "review"):
        initial = stage([0])
        msg = {
            "sequence": "Continue the previous step.",
            "reflect": "Recheck your own proposal.",
            "review": "You are lead reviewer. Correct your worker.",
            "shared": "Read the shared board.",
            "persistent": "Read the saved board.",
        }[mode]
        if mode == "persistent":
            path = root / "memory.json"
            path.write_text(json.dumps(initial))
            initial = json.loads(path.read_text())
        pick = majority(stage([1], msg + " Prior proposal " + str(initial)))
    elif mode == "debate":
        prior = stage(range(2))
        pick = majority(stage([2, 3], "Reconsider the two proposals " + str(prior)))
    elif mode == "tournament":
        prior = stage(range(4))

        def duel(i, pair):
            answer = majority(stage([i], "Select between " + str(pair)))
            return answer if answer in pair else (pair[0] if pair else None)

        winners = [duel(4 + j, prior[j * 2 : j * 2 + 2]) for j in range(2)]
        pick = duel(6, winners)
    else:
        pick = majority(stage(range(size)))

    def write(path, choice):
        lines = code(choice)
        if idx < 3:
            for j, line in enumerate(lines):
                (path / f"part{j}.py").write_text(line + "\n")
        else:
            (path / "shared.py").write_text("\n".join(lines) + "\n")

    writes = 0
    for i, d in enumerate(log[:size]):
        if "error" not in d:
            write(root / str(i) if mode == "worktrees" else root / "base", d["reply"])
            writes += 1
    ok = False
    if pick:
        write(root / "base", pick)
        scope = {}
        files = ["part0.py", "part1.py"] if idx < 3 else ["shared.py"]
        # Source is always selected from TASKS. Never execute model text.
        for file in files:
            exec((root / "base" / file).read_text(), scope)  # noqa: S102 - fixed TASKS only
        ok = all([scope[p[0]](v) for v in values] == p[3] for p in parts)
    seconds = round(perf_counter() - start, 6)
    tokens = sum(d["input"] + d["output"] for d in log)
    reason = (
        "request"
        if any("error" in d for d in log)
        else "timeout"
        if seconds > args.seconds
        else "tokens"
        if tokens > args.tokens
        else "wrong"
        if not ok
        else "pass"
    )
    return {
        "task": name,
        "layout": "separate" if idx < 3 else "shared",
        "repeat": rep,
        "arm": arm,
        "workers": size,
        "choice": pick,
        "seconds": seconds,
        "tokens": tokens,
        "turns": len(log),
        "writes": writes,
        "retries": 0,
        "disagreement": len({d["reply"] for d in log[:size]}) > 1,
        "outcome": reason,
        "trace": log,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--urls",
        nargs=2,
        default=["http://127.0.0.1:18471/v1", "http://127.0.0.1:18472/v1"],
    )
    ap.add_argument("--models", nargs=2, default=["coder", "general"])
    ap.add_argument("--arms", nargs="+", choices=ARMS, default=list(ARMS))
    ap.add_argument("--repeats", type=int, default=3)
    ap.add_argument("--seconds", type=float, default=30)
    ap.add_argument("--tokens", type=int, default=4096)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    jobs = list(itertools.product(range(6), range(args.repeats), args.arms))
    random.Random(2027).shuffle(jobs)
    with tempfile.TemporaryDirectory() as folder, open(args.out, "x") as out:
        root = Path(folder)
        workspace(root)
        for i, j in enumerate(jobs):
            row = trial(j, args, root)
            print(json.dumps(row), file=out, flush=True)
            print(i, row["arm"], row["outcome"], row["seconds"], flush=True)


if __name__ == "__main__":
    main()
