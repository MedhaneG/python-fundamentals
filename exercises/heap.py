"""Heap / Priority Queue implementation."""
from typing import List, Any, Optional


class MinHeap:
    """Min-heap implementation."""

    def __init__(self):
        self._data: List = []

    def push(self, val):
        self._data.append(val)
        self._sift_up(len(self._data) - 1)

    def pop(self) -> Optional[Any]:
        if not self._data:
            return None
        if len(self._data) == 1:
            return self._data.pop()
        root = self._data[0]
        self._data[0] = self._data.pop()
        self._sift_down(0)
        return root

    def peek(self) -> Optional[Any]:
        return self._data[0] if self._data else None

    @property
    def size(self) -> int:
        return len(self._data)

    def _sift_up(self, idx):
        while idx > 0:
            parent = (idx - 1) // 2
            if self._data[idx] < self._data[parent]:
                self._data[idx], self._data[parent] = self._data[parent], self._data[idx]
                idx = parent
            else:
                break

    def _sift_down(self, idx):
        n = len(self._data)
        while True:
            smallest = idx
            left = 2 * idx + 1
            right = 2 * idx + 2
            if left < n and self._data[left] < self._data[smallest]:
                smallest = left
            if right < n and self._data[right] < self._data[smallest]:
                smallest = right
            if smallest != idx:
                self._data[idx], self._data[smallest] = self._data[smallest], self._data[idx]
                idx = smallest
            else:
                break


def heap_sort(arr: List[int]) -> List[int]:
    """Sort using a min-heap."""
    h = MinHeap()
    for val in arr:
        h.push(val)
    result = []
    while h.size:
        result.append(h.pop())
    return result
