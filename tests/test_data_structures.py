"""Tests for additional data structures."""
from exercises.matrix import transpose, multiply, rotate_90, spiral_order
from exercises.heap import MinHeap, heap_sort


class TestMatrix:
    def test_transpose(self):
        m = [[1, 2, 3], [4, 5, 6]]
        assert transpose(m) == [[1, 4], [2, 5], [3, 6]]

    def test_multiply(self):
        a = [[1, 2], [3, 4]]
        b = [[5, 6], [7, 8]]
        assert multiply(a, b) == [[19, 22], [43, 50]]

    def test_rotate(self):
        m = [[1, 2], [3, 4]]
        assert rotate_90(m) == [[3, 1], [4, 2]]

    def test_spiral(self):
        m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        assert spiral_order(m) == [1, 2, 3, 6, 9, 8, 7, 4, 5]


class TestHeap:
    def test_min_heap(self):
        h = MinHeap()
        for v in [5, 3, 7, 1, 4]:
            h.push(v)
        assert h.pop() == 1
        assert h.pop() == 3

    def test_heap_sort(self):
        assert heap_sort([5, 2, 8, 1, 9]) == [1, 2, 5, 8, 9]
