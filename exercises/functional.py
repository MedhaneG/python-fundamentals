"""Functional programming patterns."""
from typing import Callable, List, TypeVar, Any
from functools import reduce

T = TypeVar("T")


def curry(func: Callable) -> Callable:
    """Auto-curry a function."""
    import inspect
    arity = len(inspect.signature(func).parameters)
    def curried(*args):
        if len(args) >= arity:
            return func(*args[:arity])
        return lambda *more: curried(*args, *more)
    return curried


def flat_map(func: Callable, items: List) -> List:
    """Map then flatten one level."""
    result = []
    for item in items:
        mapped = func(item)
        if isinstance(mapped, list):
            result.extend(mapped)
        else:
            result.append(mapped)
    return result


def zip_with(func: Callable, *iterables) -> List:
    """Zip iterables and apply function to each tuple."""
    return [func(*args) for args in zip(*iterables)]


def scan(func: Callable, items: List[T], initial: T) -> List[T]:
    """Like reduce but returns all intermediate results."""
    result = [initial]
    acc = initial
    for item in items:
        acc = func(acc, item)
        result.append(acc)
    return result


def group_consecutive(items: List) -> List[List]:
    """Group consecutive equal elements."""
    if not items:
        return []
    groups = [[items[0]]]
    for item in items[1:]:
        if item == groups[-1][-1]:
            groups[-1].append(item)
        else:
            groups.append([item])
    return groups


def partition(pred: Callable[[T], bool], items: List[T]) -> tuple:
    """Split into (truthy, falsy) based on predicate."""
    yes, no = [], []
    for item in items:
        (yes if pred(item) else no).append(item)
    return yes, no
