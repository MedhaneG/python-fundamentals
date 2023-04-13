"""Tests for recursion and tree exercises."""
import pytest
from exercises.recursion import (
    factorial, fibonacci, fibonacci_memo, fibonacci_iterative,
    sum_nested, power
)
from exercises.trees import TreeNode, inorder, preorder, level_order, max_depth, is_valid_bst


class TestFactorial:
    def test_zero(self):
        assert factorial(0) == 1

    def test_five(self):
        assert factorial(5) == 120

    def test_negative(self):
        with pytest.raises(ValueError):
            factorial(-1)


class TestFibonacci:
    def test_base(self):
        assert fibonacci(0) == 0
        assert fibonacci(1) == 1

    def test_ten(self):
        assert fibonacci(10) == 55

    def test_memo_matches_iterative(self):
        for i in range(20):
            assert fibonacci_memo(i) == fibonacci_iterative(i)


class TestSumNested:
    def test_flat(self):
        assert sum_nested([1, 2, 3]) == 6

    def test_nested(self):
        assert sum_nested([1, [2, [3, 4]], 5]) == 15


class TestPower:
    def test_positive(self):
        assert power(2, 10) == 1024

    def test_zero_exp(self):
        assert power(5, 0) == 1

    def test_negative_exp(self):
        assert power(2, -1) == 0.5


class TestTree:
    def setup_method(self):
        self.root = TreeNode(4,
            TreeNode(2, TreeNode(1), TreeNode(3)),
            TreeNode(6, TreeNode(5), TreeNode(7))
        )

    def test_inorder(self):
        assert inorder(self.root) == [1, 2, 3, 4, 5, 6, 7]

    def test_level_order(self):
        assert level_order(self.root) == [[4], [2, 6], [1, 3, 5, 7]]

    def test_depth(self):
        assert max_depth(self.root) == 3

    def test_valid_bst(self):
        assert is_valid_bst(self.root) is True
