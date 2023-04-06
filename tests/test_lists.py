"""Tests for list exercises."""
import pytest
from exercises.lists import (
    flatten, chunk, deduplicate, rotate,
    find_pairs_with_sum, merge_sorted, sliding_window_max
)


class TestFlatten:
    def test_nested(self):
        assert flatten([1, [2, 3], [4, [5, 6]]]) == [1, 2, 3, 4, 5, 6]

    def test_flat(self):
        assert flatten([1, 2, 3]) == [1, 2, 3]

    def test_empty(self):
        assert flatten([]) == []


class TestChunk:
    def test_even(self):
        assert chunk([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]

    def test_uneven(self):
        assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]

    def test_invalid_size(self):
        with pytest.raises(ValueError):
            chunk([1, 2], 0)


class TestDeduplicate:
    def test_with_dupes(self):
        assert deduplicate([1, 2, 2, 3, 1]) == [1, 2, 3]

    def test_preserves_order(self):
        assert deduplicate([3, 1, 2, 1, 3]) == [3, 1, 2]


class TestRotate:
    def test_right(self):
        assert rotate([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3]

    def test_full(self):
        assert rotate([1, 2, 3], 3) == [1, 2, 3]

    def test_empty(self):
        assert rotate([], 5) == []


class TestPairsWithSum:
    def test_found(self):
        assert find_pairs_with_sum([1, 2, 3, 4, 5], 6) == [(1, 5), (2, 4)]

    def test_none(self):
        assert find_pairs_with_sum([1, 2, 3], 10) == []


class TestMergeSorted:
    def test_basic(self):
        assert merge_sorted([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]

    def test_empty(self):
        assert merge_sorted([], [1, 2]) == [1, 2]


class TestSlidingWindowMax:
    def test_basic(self):
        assert sliding_window_max([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
