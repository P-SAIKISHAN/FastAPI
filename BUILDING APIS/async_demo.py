import time 
from timeit import default_timer as timer
import asyncio

async def run_task(name, seconds):
    print(f"Task {name} started at: {timer()}")
    await asyncio.sleep(seconds)
    print(f"Task {name} completed at: {timer()}")

async def main():
    start = timer()
    await asyncio.gather(
        run_task("A", 2),
        run_task("B", 3),
        run_task("C", 1)
    )
    print(f"Total time taken: {timer() - start:2f}s")

asyncio.run(main())