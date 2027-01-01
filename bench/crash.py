"""Exercise two independent SQLite stores with concurrent callers and abrupt exits."""

import argparse
import json
import multiprocessing
import os
import platform
import sqlite3
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path
from threading import Barrier

RULES = ["check", "claim", "pending", "key", "both"]
CUTS = {"clean": 0, "before": 71, "between": 72, "after": 73}
WIDTHS = [1, 2, 4, 8]


def connect(folder, name):
    return sqlite3.connect(
        folder / (name + ".sqlite"), timeout=30, isolation_level=None
    )


def setup(folder):
    with (
        closing(connect(folder, "sender")) as s,
        closing(connect(folder, "receiver")) as r,
    ):
        s.execute("CREATE TABLE tickets(id TEXT PRIMARY KEY, state TEXT)")
        r.execute("CREATE TABLE effects(id TEXT, token TEXT UNIQUE, receipt TEXT)")


def local(s, ticket):
    row = s.execute("SELECT state FROM tickets WHERE id=?", (ticket,)).fetchone()
    return row[0] if row else "empty"


def snapshot(folder, ticket):
    with (
        closing(connect(folder, "sender")) as s,
        closing(connect(folder, "receiver")) as r,
    ):
        rows = r.execute(
            "SELECT id,token,receipt FROM effects WHERE id=? ORDER BY rowid", (ticket,)
        ).fetchall()
        return {"local": local(s, ticket), "rows": rows}


def admit(s, ticket, rule, seen, recovery):
    if seen == "done":
        return False
    if rule in ("check", "key"):
        return True
    if recovery and seen == "pending":
        return True
    state = "claimed" if rule == "claim" else "pending"
    return (
        s.execute(
            "INSERT OR IGNORE INTO tickets VALUES (?,?)", (ticket, state)
        ).rowcount
        == 1
    )


def deliver(r, ticket, rule):
    token = ticket if rule in ("key", "both") else None
    receipt = "ack " + ticket
    added = r.execute(
        "INSERT INTO effects VALUES (?,?,?) ON CONFLICT(token) DO NOTHING",
        (ticket, token, receipt),
    ).rowcount
    if not added:
        assert r.execute(
            "SELECT receipt FROM effects WHERE token=?", (ticket,)
        ).fetchone() == (receipt,)
    return "commit" if added else "reuse"


def confirm(s, ticket):
    s.execute(
        "INSERT INTO tickets VALUES (?, 'done') ON CONFLICT(id) DO UPDATE SET state='done'",
        (ticket,),
    )


def initial(folder, ticket, rule, width, cut, pipe):
    trace = [{} for _ in range(width)]

    def boundary(point):
        if cut == point:
            pipe.send(trace)
            pipe.close()
            if CUTS[cut]:
                os._exit(CUTS[cut])

    reads = Barrier(width, timeout=45)
    decisions = Barrier(width, action=lambda: boundary("before"), timeout=45)
    delivered = Barrier(width, action=lambda: boundary("between"), timeout=45)
    confirmed = Barrier(width, action=lambda: boundary("after"), timeout=45)

    def worker(i):
        with (
            closing(connect(folder, "sender")) as s,
            closing(connect(folder, "receiver")) as r,
        ):
            t = trace[i]
            t["saw"] = local(s, ticket)
            reads.wait()
            t["admitted"] = admit(s, ticket, rule, t["saw"], False)
            decisions.wait()
            if t["admitted"]:
                t["send"] = deliver(r, ticket, rule)
            delivered.wait()
            if t["admitted"]:
                confirm(s, ticket)
                t["confirmed"] = True
            confirmed.wait()

    with ThreadPoolExecutor(max_workers=width) as pool:
        list(pool.map(worker, range(width)))
    boundary("clean")


def recover(folder, ticket, rule):
    with (
        closing(connect(folder, "sender")) as s,
        closing(connect(folder, "receiver")) as r,
    ):
        state = local(s, ticket)
        if not admit(s, ticket, rule, state, True):
            return "skip"
        action = deliver(r, ticket, rule)
        confirm(s, ticket)
        return action


def measure(ctx, folder, ticket, rule, width, cut, rep):
    read, write = ctx.Pipe(duplex=False)
    begin = time.perf_counter()
    child = ctx.Process(target=initial, args=(folder, ticket, rule, width, cut, write))
    child.start()
    write.close()
    child.join(timeout=110)
    if child.exitcode != CUTS[cut]:
        raise RuntimeError((ticket, child.exitcode))
    with read:
        trace = read.recv()
    before = snapshot(folder, ticket)
    recovery = recover(folder, ticket, rule) if cut != "clean" else "none"
    final = snapshot(folder, ticket)
    return {
        "id": ticket,
        "rule": rule,
        "width": width,
        "cut": cut,
        "rep": rep,
        "exit": child.exitcode,
        "workers": trace,
        "before": before,
        "recovery": recovery,
        "final": final,
        "ms": round((time.perf_counter() - begin) * 1000, 3),
    }


def run(out):
    ctx = multiprocessing.get_context("forkserver")
    records = []
    with tempfile.TemporaryDirectory() as tmp:
        # Isolate competing policies even when their logical ticket IDs match.
        for rule in RULES:
            folder = Path(tmp) / rule
            folder.mkdir()
            setup(folder)
        for i in range(5):
            for width in WIDTHS:
                for cut in CUTS:
                    ticket = f"{width}-{cut}-{i + 1}"
                    for rule in RULES[i:] + RULES[:i]:
                        records.append(
                            measure(
                                ctx, Path(tmp) / rule, ticket, rule, width, cut, i + 1
                            )
                        )
                print("Finished", len(records), flush=True)
    with out.open("x") as f:
        json.dump(
            {
                "python": platform.python_version(),
                "sqlite": sqlite3.sqlite_version,
                "platform": platform.system() + " " + platform.machine(),
                "records": records,
            },
            f,
            separators=(",", ":"),
        )
        f.write("\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("out", type=Path)
    run(parser.parse_args().out)
