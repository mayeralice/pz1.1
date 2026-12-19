import asyncio
from contextlib import asynccontextmanager


@asynccontextmanager
async def portal(log):
    await asyncio.sleep(0)
    gate = {"open": True}
    log.append("open")

    try:
        yield gate
    finally:
        await asyncio.sleep(0)
        gate["open"] = False
        log.append("close")


async def visitor(log, ready):
    async with portal(log) as gate:
        assert gate["open"]
        log.append("work")
        ready.set()
        await asyncio.Event().wait()