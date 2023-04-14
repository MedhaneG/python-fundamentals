"""Recursion exercises."""
from typing import List


def factorial(n: int) -> int:
    """Calculate factorial recursively."""
    if n < 0:
        raise ValueError("Factorial undefined for negative numbers")
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def fibonacci(n: int) -> int:
    """Nth Fibonacci number (recursive, naive)."""
    if n < 0:
        raise ValueError("Undefined for negative indices")
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def sum_nested(data) -> int:
    """Sum all numbers in a nested structure."""
    if isinstance(data, (int, float)):
        return data
    if isinstance(data, (list, tuple)):
        return sum(sum_nested(item) for item in data)
    return 0


def power(base: float, exp: int) -> float:
    """Fast exponentiation using recursion."""
    if exp == 0:
        return 1
    if exp < 0:
        return 1 / power(base, -exp)
    if exp % 2 == 0:
        half = power(base, exp // 2)
        return half * half
    return base * power(base, exp - 1)


def fibonacci_memo(n: int, memo: dict = None) -> int:
    """Fibonacci with memoization."""
    if memo is None:
        memo = {}
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fibonacci_memo(n - 1, memo) + fibonacci_memo(n - 2, memo)
    return memo[n]


def fibonacci_iterative(n: int) -> int:
    """Iterative fibonacci for large n."""
    if n <= 1:
        return n
    prev, curr = 0, 1
    for _ in range(2, n + 1):
        prev, curr = curr, prev + curr
    return curr


def flatten_recursive(nested) -> list:
    """Recursively flatten any nested iterable."""
    result = []
    for item in nested:
        if hasattr(item, "__iter__") and not isinstance(item, (str, bytes)):
            result.extend(flatten_recursive(item))
        else:
            result.append(item)
    return result


import sys

def safe_factorial(n: int) -> int:
    """Factorial that falls back to iterative for large n."""
    if n < 0:
        raise ValueError("Factorial undefined for negative numbers")
    if n > 900:
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result
    return factorial(n)


def tail_recursive_sum(lst, acc=0):
    """Tail-recursive list sum (demonstrative)."""
    if not lst:
        return acc
    return tail_recursive_sum(lst[1:], acc + lst[0])
