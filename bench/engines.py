"""Fan-out/fan-in with LangGraph Send and LlamaIndex workflow events."""

import asyncio
import operator
from typing import Annotated, TypedDict

from langgraph.graph import END, START, StateGraph
from langgraph.types import Send
from workflows import Context, Workflow, step
from workflows.events import Event, StartEvent, StopEvent


class State(TypedDict):
    jobs: list
    results: Annotated[list, operator.add]
    worker: object


def dispatch(state):
    return [Send("repair", (state["worker"], job)) for job in state["jobs"]]


async def repair(item):
    return {"results": [await asyncio.to_thread(*item)]}


builder = StateGraph(State)
builder.add_node("repair", repair)
builder.add_conditional_edges(START, dispatch, ["repair"])
builder.add_edge("repair", END)
program = builder.compile()


async def graph(jobs, worker):
    return (await program.ainvoke({"jobs": jobs, "worker": worker, "results": []}))[
        "results"
    ]


class Job(Event):
    item: tuple
    total: int


class Done(Event):
    value: dict
    total: int


class Pipeline(Workflow):
    @step
    async def start(self, ctx: Context, ev: StartEvent) -> Job | None:
        for item in ev.jobs:
            ctx.send_event(Job(item=item, total=len(ev.jobs)))

    @step(num_workers=4)
    async def solve(self, ev: Job) -> Done:
        return Done(value=await asyncio.to_thread(self.worker, ev.item), total=ev.total)

    @step
    async def gather(self, ctx: Context, ev: Done) -> StopEvent | None:
        batch = ctx.collect_events(ev, [Done] * ev.total)
        if batch:
            return StopEvent(result=[x.value for x in batch])


async def flow(jobs, worker):
    pipeline = Pipeline(timeout=180)
    pipeline.worker = worker
    return await pipeline.run(jobs=jobs)
