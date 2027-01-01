import asyncio

from engines import flow, graph
from race import direct


async def test():
    for fn in [direct, graph, flow]:
        for count in (1, 2, 3, 4):
            jobs = [("sample", i) for i in range(count)]
            result = await fn(jobs, lambda job: {"seed": job[1]})
            assert sorted(r["seed"] for r in result) == list(range(count))
        print(fn.__name__, "OK")


asyncio.run(test())
