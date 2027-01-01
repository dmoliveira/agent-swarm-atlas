"""Measure application-level recovery across the same two SDKs as the handoff test."""

import argparse
import asyncio
import json
import platform
import socket
import sqlite3
import subprocess
import tempfile
from importlib.metadata import version
from pathlib import Path

import uvicorn
from run import ROOT, Receipt, Service, new_text_message
from starlette.responses import JSONResponse, PlainTextResponse

POLICIES = ["stop", "resend", "lookup", "late", "memory", "sqlite"]
CASES = ["clean", "before", "after", "stale", "pending", "reset", "twice"]


class Ledger(Receipt):
    def __init__(self, path):
        self.path = path
        self.open()
        self.db.execute(
            "CREATE TABLE effects (scope TEXT, ticket TEXT, token TEXT, receipt TEXT, UNIQUE(scope, token))"
        )

    def open(self):
        self.cache = {}
        self.db = sqlite3.connect(self.path)

    def begin(self, task):
        self.task = task
        self.scope = task["policy"] + "-" + task["id"]
        self.events = []
        self.sends = []
        self.cache = {}
        self.pending = None

    def write(self, operation):
        token = operation["key"]
        memory = self.task["policy"] == "memory"
        if memory and token in self.cache:
            self.events.append("cached")
            return self.cache[token]
        receipt = "ack " + operation["ticket"]
        with self.db:
            result = self.db.execute(
                "INSERT INTO effects VALUES (?,?,?,?) ON CONFLICT(scope, token) DO NOTHING",
                (self.scope, operation["ticket"], None if memory else token, receipt),
            )
            if result.rowcount == 0:
                self.events.append("stored")
                return self.db.execute(
                    "SELECT receipt FROM effects WHERE scope=? AND token=?",
                    (self.scope, token),
                ).fetchone()[0]
        if memory and token:
            self.cache[token] = receipt
        self.events.append("commit")
        return receipt

    def rows(self):
        return self.db.execute(
            "SELECT ticket,receipt FROM effects WHERE scope=?", (self.scope,)
        ).fetchall()

    async def execute(self, context, event_queue):
        operation = json.loads(context.get_user_input())
        assert operation == self.sends[-1]["operation"]
        assert context.message.message_id == self.sends[-1]["message"]
        if self.task["case"] == "pending" and len(self.sends) == 1:
            self.pending = operation
            self.events.append("queue")
            result = "queued"
        else:
            result = self.write(operation)
        await event_queue.enqueue_event(new_text_message(result))


class Fixture(Service):
    def __init__(self, base, ledger):
        super().__init__(base, ledger)
        self.path = "/a"
        self.events = []

    async def __call__(self, scope, receive, send):
        db = self.executor
        if scope["method"] == "GET":
            if scope["path"] == "/.well-known/agent-card.json":
                return await super().__call__(scope, receive, send)
            assert scope["path"] == "/record/" + db.task["id"]
            rows = [] if db.task["case"] == "stale" else db.rows()
            db.events.append("hit" if rows else "miss")
            return await JSONResponse({"receipt": rows[0][1] if rows else ""})(
                scope, receive, send
            )
        assert scope["method"] == "POST" and scope["path"] == self.path
        chunks = []
        while True:
            chunk = await receive()
            assert chunk["type"] == "http.request"
            chunks.append(chunk["body"])
            if not chunk.get("more_body"):
                break
        body = b"".join(chunks)
        msg = json.loads(body)["params"]["message"]
        operation = json.loads(msg["parts"][0]["text"])
        assert operation["ticket"] == db.task["id"]
        db.sends.append({"message": msg["messageId"], "operation": operation})
        db.events.append("keyed" if operation["key"] else "send")
        first = len(db.sends) == 1
        case = db.task["case"]

        async def replay():
            return {"type": "http.request", "body": body, "more_body": False}

        captured = []

        async def capture(event):
            captured.append(event)

        if first and case == "before":
            db.events.append("refused")
        else:
            await self.apps[self.path](scope, replay, capture)
            assert captured[0]["status"] == 200
            assert "error" not in json.loads(
                b"".join(x.get("body", b"") for x in captured)
            )
            if case == "clean" or (not first and case != "twice"):
                db.events.append("reply")
                for event in captured:
                    await send(event)
                return
            if first and case == "reset":
                db.db.close()
                db.open()
                db.events.append("reset")
        db.events.append("503")
        await PlainTextResponse("unknown outcome", status_code=503)(
            scope, receive, send
        )


async def main(out, folder, follow):
    policies = ["sqlite", "first", "last"] if follow else POLICIES
    sock = socket.socket()
    sock.bind(("127.0.0.1", 0))
    base = f"http://127.0.0.1:{sock.getsockname()[1]}"
    db = Ledger(folder / "ledger.sqlite")
    service = Fixture(base, db)
    server = uvicorn.Server(
        uvicorn.Config(service, log_level="error", lifespan="off", access_log=False)
    )
    worker = asyncio.create_task(server.serve(sockets=[sock]))
    while not server.started:
        if worker.done():
            await worker
        await asyncio.sleep(0.01)
    node = await asyncio.create_subprocess_exec(
        "node",
        str(ROOT / "receipts.mjs"),
        base,
        stdin=asyncio.subprocess.PIPE,
        stdout=asyncio.subprocess.PIPE,
    )
    records = []
    try:
        for rep in range(6 if out else 1):
            for case in CASES if out else ["clean"]:
                for policy in (
                    policies[rep % len(policies) :] + policies[: rep % len(policies)]
                    if out
                    else ["stop"]
                ):
                    task = {
                        "policy": policy,
                        "case": case,
                        "repeat": rep + 1,
                        "id": f"{case}-{rep + 1}",
                    }
                    db.begin(task)
                    node.stdin.write((json.dumps(task) + "\n").encode())
                    await node.stdin.drain()
                    raw = await asyncio.wait_for(node.stdout.readline(), timeout=30)
                    if not raw:
                        raise RuntimeError("Client exited")
                    result = json.loads(raw)
                    if db.pending:
                        db.events.append("settle")
                        db.write(db.pending)
                    records.append(
                        {
                            **task,
                            **result,
                            "events": db.events,
                            "sends": db.sends,
                            "rows": db.rows(),
                        }
                    )
            print("Completed", len(records), flush=True)
    finally:
        node.stdin.close()
        await node.wait()
        db.db.close()
        server.should_exit = True
        await worker
        sock.close()
    assert service.events == ["card"]
    if not out:
        assert records[0]["reply"] == "ack clean-1"
        return
    env = {
        "python": platform.python_version(),
        "node": (
            await asyncio.to_thread(
                subprocess.check_output, ["node", "--version"], text=True
            )
        ).strip(),
        "python_sdk": version("a2a-sdk"),
        "js_sdk": json.loads(
            (ROOT / "node_modules/@a2a-js/sdk/package.json").read_text()
        )["version"],
        "sqlite": sqlite3.sqlite_version,
        "platform": platform.system() + " " + platform.machine(),
    }
    with out.open("x") as stream:
        stream.write(
            json.dumps({"environment": env, "records": records}, separators=(",", ":"))
            + "\n"
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path)
    parser.add_argument("--follow", action="store_true")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        asyncio.run(main(args.out, Path(tmp), args.follow))
