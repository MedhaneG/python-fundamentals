"""Tests for generators and iterators."""
from exercises.generators import (
    fibonacci_gen, range_gen, chunk_gen, flatten_gen, take, InfiniteCounter
)


class TestFibGen:
    def test_first_ten(self):
        expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
        assert list(take(10, fibonacci_gen())) == expected


class TestRangeGen:
    def test_basic(self):
        assert list(range_gen(0, 5)) == [0, 1, 2, 3, 4]

    def test_step(self):
        assert list(range_gen(0, 10, 3)) == [0, 3, 6, 9]

    def test_negative(self):
        assert list(range_gen(5, 0, -1)) == [5, 4, 3, 2, 1]


class TestChunkGen:
    def test_even(self):
        assert list(chunk_gen(range(6), 2)) == [[0, 1], [2, 3], [4, 5]]

    def test_remainder(self):
        assert list(chunk_gen(range(5), 2)) == [[0, 1], [2, 3], [4]]


class TestFlattenGen:
    def test_nested(self):
        assert list(flatten_gen([1, [2, [3, 4]], 5])) == [1, 2, 3, 4, 5]


class TestInfiniteCounter:
    def test_first_five(self):
        counter = InfiniteCounter(10, 5)
        result = [next(counter) for _ in range(5)]
        assert result == [10, 15, 20, 25, 30]
