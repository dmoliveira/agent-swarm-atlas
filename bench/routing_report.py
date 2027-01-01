"""Build adaptive policy tables and per-attempt evidence without inference."""

import argparse
import csv
import json
from functools import cache

from analyze import compare
from diversity_report import BASE, key, records
from repairs import CASES, TASKS, query
from routing import (
    DUPLICATE,
    GATES,
    POLICIES,
    PROBES,
    decide,
    expected,
    fixtures,
    protocol,
)

TEST = fixtures()
ROTATE = {"hybrid", "recruit", "full"}
FIXED = {"small", "large", "locked", "vote"}


def batches():
    groups = {
        key(r): {"big": r["trace"][0]}
        for r in records(BASE / "experiments/model3.jsonl")
    }
    for r in records(BASE / "diversity/batches.jsonl"):
        if r["arm"] not in ("methods", "plain"):
            continue
        for i, t in enumerate(r["trace"]):
            groups[key(r)][r["arm"][0] + str(i)] = t
    assert set(groups) == {f"{task}-{i}" for task in TASKS for i in range(3)}
    for id, group in groups.items():
        assert len(group) == 9
        assert all(
            t["seed"] == 1000 + 10 * int(id[-1]) + (0 if k == "big" else int(k[-1]))
            for k, t in group.items()
        )
    return groups


@cache
def features(task, sql):
    return {
        "sample": query(sql, CASES[0]),
        "probes": [query(sql, c) == expected(task, c) for c in [*PROBES, DUPLICATE]],
    }


@cache
def grade(task, sql):
    return all(query(sql, c) == expected(task, c) for c in TEST)


def evaluate(pool, id, policy, gate, rotation):
    task = id.rsplit("-", 1)[0]

    def fetch(name):
        return features(task, pool[name]["sql"])

    path, pick, reason = decide(policy, gate, fetch, rotation)
    assert pick in path and len(set(path)) == len(path)
    trace = [pool[w] for w in path]
    passed = grade(task, pool[pick]["sql"])
    return {
        "trace": trace,
        "turns": len(path),
        "seconds": None,
        "outcome": "pass" if passed else "wrong",
        "skipped_pass": not passed
        and any(grade(task, pool[w]["sql"]) for w in POLICIES[policy] if w not in path),
        "path": path,
        "pick": pick,
        "reason": reason,
        "passed": passed,
        "tokens": sum(t["input"] + t["output"] for t in trace),
        "big_tokens": sum(
            pool[k]["input"] + pool[k]["output"] for k in path if k == "big"
        ),
        "early": len(path) < len(POLICIES[policy]),
    }


def stats(name, g, anchor, gate, rotation):
    winners = {k for k, r in g.items() if r["passed"]}
    ref = {k for k, r in anchor.items() if r["passed"]}
    calls = sum(r["turns"] for r in g.values())
    tokens = sum(r["tokens"] for r in g.values())
    return {
        "policy": name,
        "gate": "none" if name in FIXED else gate,
        "rotation": rotation,
        "passes": len(winners),
        "tickets": len({k.rsplit("-", 1)[0] for k in winners}),
        "gained": len(winners - ref),
        "lost": len(ref - winners),
        "calls": calls,
        "large_calls": sum("big" in r["path"] for r in g.values()),
        "tokens": tokens,
        "large_tokens": sum(r["big_tokens"] for r in g.values()),
        "tokens_per_pass": round(tokens / len(winners), 1) if winners else None,
        "probe_queries": calls * GATES[gate][0] if name not in FIXED else 0,
        "sample_queries": calls if name in ("locked", "vote") else 0,
        "early": sum(r["early"] for r in g.values()),
        "wrong_early": sum(r["early"] and not r["passed"] for r in g.values()),
        "skipped_pass": sum(r["skipped_pass"] for r in g.values()),
        "extra_turn_trials": sum(
            r["turns"] > anchor[k]["turns"] and r["passed"] >= anchor[k]["passed"]
            for k, r in g.items()
        ),
    }


def build(folder, tool=None):
    assert json.loads((BASE / "adaptive/protocol.json").read_text()) == json.loads(
        json.dumps(protocol())
    )
    pool = batches()

    def run(name, gate="strict", rotation=0):
        return {
            k: evaluate(c, k, name, gate, rotation) for k, c in sorted(pool.items())
        }

    anchor = run("vote")
    table = []
    paths = {}
    efficiency = {}
    for name in POLICIES:
        for gate in ["strict"] if name in FIXED else GATES:
            for rot in range(4) if name in ROTATE else [0]:
                g = run(name, gate, rot)
                row = stats(name, g, anchor, gate, rot)
                table.append(row)
                code = f"{name}/{row['gate']}/{rot}"
                paths[code] = {
                    k: {
                        field: r[field]
                        for field in [
                            "path",
                            "pick",
                            "reason",
                            "passed",
                            "tokens",
                            "early",
                            "skipped_pass",
                        ]
                    }
                    for k, r in g.items()
                }
                if name == "locked":
                    assert all(r["pick"] == anchor[k]["pick"] for k, r in g.items())
                if tool and not rot and gate == "strict":
                    if name != "vote":
                        efficiency[name + "/vote"] = compare(anchor, g, tool)
                    if name != "small":
                        efficiency[name + "/small"] = compare(run("small"), g, tool)
                    if name == "hybrid":
                        efficiency[name + "/full"] = compare(run("full"), g, tool)
    with (folder / "summary.csv").open("w") as f:
        writer = csv.DictWriter(f, fieldnames=list(table[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(table)
    if tool:
        (folder / "efficiency.json").write_text(json.dumps(efficiency, indent=2) + "\n")
    evidence = {}
    for k, group in sorted(pool.items()):
        task = k.rsplit("-", 1)[0]
        signatures = []
        evidence[k] = {}
        for worker, t in group.items():
            feat = features(task, t["sql"])
            sample = feat["sample"]
            if sample is not None and sample not in signatures:
                signatures.append(sample)
            evidence[k][worker] = {
                "sql": t["sql"],
                "seed": t["seed"],
                "input": t["input"],
                "output": t["output"],
                "sample": None if sample is None else signatures.index(sample),
                "probes": feat["probes"],
                "passed": grade(task, t["sql"]),
            }
    (folder / "routes.json").write_text(
        json.dumps(
            {
                "table": table,
                "paths": paths,
                "candidates": evidence,
                "issues": {k: t[0] for k, t in TASKS.items()},
            },
            separators=(",", ":"),
        )
        + "\n"
    )
    return table


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--tool")
    args = parser.parse_args()
    build(BASE / "adaptive", args.tool)
