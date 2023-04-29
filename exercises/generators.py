"""Generator and iterator exercises."""
from typing import Iterator, Callable


def fibonacci_gen() -> Iterator[int]:
    """Infinite Fibonacci generator."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def range_gen(start: int, stop: int, step: int = 1) -> Iterator[int]:
    """Custom range generator."""
    current = start
    while (step > 0 and current < stop) or (step < 0 and current > stop):
        yield current
        current += step


def chunk_gen(iterable, size: int):
    """Yield chunks of given size from iterable."""
    chunk = []
    for item in iterable:
        chunk.append(item)
        if len(chunk) == size:
            yield chunk
            chunk = []
    if chunk:
        yield chunk


def flatten_gen(nested):
    """Lazily flatten nested iterables."""
    for item in nested:
        if hasattr(item, "__iter__") and not isinstance(item, (str, bytes)):
            yield from flatten_gen(item)
        else:
            yield item


def take(n: int, iterable):
    """Take first n items from iterable."""
    for i, item in enumerate(iterable):
        if i >= n:
            break
        yield item


def drop_while(pred: Callable, iterable):
    """Drop items while predicate is true, then yield rest."""
    dropping = True
    for item in iterable:
        if dropping and pred(item):
            continue
        dropping = False
        yield item


class InfiniteCounter:
    """Iterator that counts forever from start."""
    def __init__(self, start=0, step=1):
        self.current = start
        self.step = step

    def __iter__(self):
        return self

    def __next__(self):
        val = self.current
        self.current += self.step
        return val
