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
