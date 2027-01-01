"""Run the official JS client against a local Python server, one task at a time."""

import argparse
import asyncio
import json
import platform
import socket
import subprocess
from importlib.metadata import version
from pathlib import Path

import uvicorn
from a2a.helpers.proto_helpers import new_text_message
from a2a.server.agent_execution import AgentExecutor
from a2a.server.request_handlers import DefaultRequestHandlerV2
from a2a.server.routes import create_agent_card_routes, create_jsonrpc_routes
from a2a.server.tasks import InMemoryTaskStore
from a2a.types import AgentCapabilities, AgentCard, AgentInterface, AgentSkill
from starlette.applications import Starlette
from starlette.responses import PlainTextResponse

ROOT = Path(__file__).resolve().parent
POLICIES = ["always", "reuse", "four", "retry"]


class Receipt(AgentExecutor):
    async def execute(self, context, event_queue):
        self.seen.append(context.get_user_input())
        await event_queue.enqueue_event(
            new_text_message("ack " + context.get_user_input())
        )

    async def cancel(self, context, event_queue):
        raise NotImplementedError


class Service:
    def __init__(self, base, executor=None):
        self.apps = {}
        self.executor = executor if executor is not None else Receipt()
        for path in ["/a", "/b"]:
            card = AgentCard(
                name="Atlas receipts",
                description="Acknowledge a ticket",
                version="1.0",
                supported_interfaces=[
                    AgentInterface(
                        url=base + path,
                        protocol_binding="JSONRPC",
                        protocol_version="1.0",
                    )
                ],
                capabilities=AgentCapabilities(),
                default_input_modes=["text/plain"],
                default_output_modes=["text/plain"],
                skills=[
                    AgentSkill(
                        id="ack",
                        name="Receipt",
                        description="Acknowledge one ticket",
                        tags=["receipt"],
                    )
                ],
            )
            handler = DefaultRequestHandlerV2(
                agent_executor=self.executor,
                task_store=InMemoryTaskStore(),
                agent_card=card,
            )
            self.apps[path] = Starlette(
                routes=create_agent_card_routes(card)
                + create_jsonrpc_routes(handler, path)
            )

    async def __call__(self, scope, receive, send):
        method, path = scope["method"], scope["path"]
        if method == "POST" and path != self.path:
            self.events.append("410")
            return await PlainTextResponse("retired before dispatch", status_code=410)(
                scope, receive, send
            )
        if method == "GET":
            assert path == "/.well-known/agent-card.json"
            self.events.append("card")
        else:
            assert method == "POST"
            self.events.append(path[1:])
        await self.apps[self.path](scope, receive, send)


async def test(service, node, policy, move, rep, ticket):
    service.path = "/b" if move and ticket > move else "/a"
    service.events = []
    service.executor.seen = []
    uid = f"case-{move}-{rep}-{ticket}"
    task = {"policy": policy, "id": uid, "ticket": ticket}
    node.stdin.write((json.dumps(task) + "\n").encode())
    await node.stdin.drain()
    raw = await asyncio.wait_for(node.stdout.readline(), timeout=15)
    if not raw:
        raise RuntimeError("Client stopped")
    result = json.loads(raw)
    if result["error"] not in ("", "retired"):
        raise ValueError(result)
    return {
        **task,
        "move": move,
        "repeat": rep,
        **result,
        "events": service.events,
        "executed": service.executor.seen,
    }


async def main(out):
    sock = socket.socket()
    sock.bind(("127.0.0.1", 0))
    base = f"http://127.0.0.1:{sock.getsockname()[1]}"
    service = Service(base)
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
        str(ROOT / "client.mjs"),
        base,
        stdin=asyncio.subprocess.PIPE,
        stdout=asyncio.subprocess.PIPE,
    )
    records = []
    try:
        smoke = await test(service, node, "always", 0, 0, 1)
        assert smoke["reply"] == "ack " + smoke["id"] and smoke["events"] == [
            "card",
            "a",
        ], smoke
        print("Smoke passed", flush=True)
        if not out:
            return
        for rep in range(1, 5):
            order = POLICIES[rep - 1 :] + POLICIES[: rep - 1]
            for move in range(12):
                for policy in order:
                    for ticket in range(1, 13):
                        records.append(
                            await test(service, node, policy, move, rep, ticket)
                        )
            print("Round", rep, "complete", flush=True)
    finally:
        node.stdin.close()
        await node.wait()
        server.should_exit = True
        await worker
        sock.close()
    env = {
        "python": platform.python_version(),
        "node": (
            await asyncio.to_thread(
                subprocess.check_output, ["node", "--version"], text=True
            )
        ).strip(),
        "platform": platform.system() + " " + platform.machine(),
        "python_sdk": version("a2a-sdk"),
        "js_sdk": json.loads(
            (ROOT / "node_modules/@a2a-js/sdk/package.json").read_text()
        )["version"],
    }
    out.write_text(
        json.dumps({"environment": env, "records": records}, separators=(",", ":"))
        + "\n"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--out", type=Path, help="Without a path only the smoke test runs"
    )
    asyncio.run(main(parser.parse_args().out))
