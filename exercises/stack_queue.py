"""Stack and Queue implementations."""
from typing import Any, Optional, List
from collections import deque


class Stack:
    """LIFO stack."""
    def __init__(self):
        self._items: List = []

    def push(self, item: Any):
        self._items.append(item)

    def pop(self) -> Optional[Any]:
        return self._items.pop() if self._items else None

    def peek(self) -> Optional[Any]:
        return self._items[-1] if self._items else None

    @property
    def is_empty(self) -> bool:
        return len(self._items) == 0

    @property
    def size(self) -> int:
        return len(self._items)


class Queue:
    """FIFO queue."""
    def __init__(self):
        self._items = deque()

    def enqueue(self, item: Any):
        self._items.append(item)

    def dequeue(self) -> Optional[Any]:
        return self._items.popleft() if self._items else None

    def peek(self) -> Optional[Any]:
        return self._items[0] if self._items else None

    @property
    def is_empty(self) -> bool:
        return len(self._items) == 0

    @property
    def size(self) -> int:
        return len(self._items)


class MinStack:
    """Stack that tracks minimum in O(1)."""
    def __init__(self):
        self._stack = []
        self._min_stack = []

    def push(self, val: int):
        self._stack.append(val)
        if not self._min_stack or val <= self._min_stack[-1]:
            self._min_stack.append(val)

    def pop(self) -> Optional[int]:
        if not self._stack:
            return None
        val = self._stack.pop()
        if val == self._min_stack[-1]:
            self._min_stack.pop()
        return val

    def get_min(self) -> Optional[int]:
        return self._min_stack[-1] if self._min_stack else None


def balanced_brackets(s: str) -> bool:
    """Check if brackets are balanced."""
    stack = []
    pairs = {")": "(", "]": "[", "}": "{"}
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()
    return len(stack) == 0
