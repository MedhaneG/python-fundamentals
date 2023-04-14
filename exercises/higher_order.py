"""Higher-order function exercises."""
from typing import Callable, List, TypeVar
from functools import reduce

T = TypeVar('T')
R = TypeVar('R')


def my_map(func: Callable[[T], R], items: List[T]) -> List[R]:
    """Implement map from scratch."""
    return [func(item) for item in items]


def my_filter(pred: Callable[[T], bool], items: List[T]) -> List[T]:
    """Implement filter from scratch."""
    return [item for item in items if pred(item)]


def my_reduce(func: Callable, items: List, initial=None):
    """Implement reduce from scratch."""
    it = iter(items)
    acc = initial if initial is not None else next(it)
    for item in it:
        acc = func(acc, item)
    return acc


def compose(*funcs: Callable) -> Callable:
    """Compose functions right to left."""
    def composed(x):
        result = x
        for f in reversed(funcs):
            result = f(result)
        return result
    return composed


def pipe(*funcs: Callable) -> Callable:
    """Pipe functions left to right."""
    def piped(x):
        result = x
        for f in funcs:
            result = f(result)
        return result
    return piped


def memoize(func: Callable) -> Callable:
    """Memoization decorator."""
    cache = {}
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]
    wrapper.cache = cache
    return wrapper
