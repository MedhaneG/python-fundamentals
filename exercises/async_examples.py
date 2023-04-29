"""Async/await examples."""
import asyncio
from typing import List


async def fetch_data(url: str, delay: float = 0.1) -> dict:
    """Simulate async data fetch."""
    await asyncio.sleep(delay)
    return {"url": url, "status": 200, "data": f"Response from {url}"}


async def fetch_all(urls: List[str]) -> List[dict]:
    """Fetch multiple URLs concurrently."""
    tasks = [fetch_data(url) for url in urls]
    return await asyncio.gather(*tasks)


async def process_batch(items: List[str], batch_size: int = 3) -> List[str]:
    """Process items in batches with concurrency limit."""
    results = []
    sem = asyncio.Semaphore(batch_size)

    async def process_one(item):
        async with sem:
            await asyncio.sleep(0.05)
            return item.upper()

    tasks = [process_one(item) for item in items]
    results = await asyncio.gather(*tasks)
    return list(results)


async def timeout_example(duration: float = 5.0):
    """Demonstrate async timeout."""
    try:
        await asyncio.wait_for(asyncio.sleep(duration), timeout=1.0)
        return "completed"
    except asyncio.TimeoutError:
        return "timed out"


async def producer_consumer():
    """Producer-consumer with asyncio.Queue."""
    queue = asyncio.Queue(maxsize=5)
    results = []

    async def producer():
        for i in range(10):
            await queue.put(i)
            await asyncio.sleep(0.01)
        await queue.put(None)  # Sentinel

    async def consumer():
        while True:
            item = await queue.get()
            if item is None:
                break
            results.append(item * 2)

    await asyncio.gather(producer(), consumer())
    return results
