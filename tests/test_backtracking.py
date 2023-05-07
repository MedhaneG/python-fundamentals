"""Tests for backtracking."""
from exercises.backtracking import permutations, combinations, subsets, n_queens


class TestPermutations:
    def test_basic(self):
        result = permutations([1, 2, 3])
        assert len(result) == 6
        assert [1, 2, 3] in result
        assert [3, 2, 1] in result


class TestCombinations:
    def test_basic(self):
        result = combinations([1, 2, 3, 4], 2)
        assert len(result) == 6
        assert [1, 2] in result


class TestSubsets:
    def test_basic(self):
        result = subsets([1, 2, 3])
        assert len(result) == 8
        assert [] in result
        assert [1, 2, 3] in result


class TestNQueens:
    def test_4_queens(self):
        result = n_queens(4)
        assert len(result) == 2

    def test_1_queen(self):
        result = n_queens(1)
        assert result == [["Q"]]
