"""Tests for sorting, searching, graph, and DP algorithms."""
import pytest
from exercises.sorting import bubble_sort, insertion_sort, merge_sort, quicksort
from exercises.searching import binary_search, find_peak, search_rotated
from exercises.graphs import Graph, bfs, dfs, dijkstra
from exercises.dynamic_programming import (
    longest_common_subsequence, knapsack_01, coin_change,
    longest_increasing_subsequence, edit_distance
)


class TestSorting:
    def test_all_sorts(self):
        arr = [5, 2, 8, 1, 9, 3]
        expected = [1, 2, 3, 5, 8, 9]
        assert bubble_sort(arr) == expected
        assert insertion_sort(arr) == expected
        assert merge_sort(arr) == expected
        assert quicksort(arr) == expected

    def test_already_sorted(self):
        arr = [1, 2, 3, 4, 5]
        assert bubble_sort(arr) == arr

    def test_empty(self):
        assert merge_sort([]) == []


class TestSearching:
    def test_binary_found(self):
        assert binary_search([1, 3, 5, 7, 9], 5) == 2

    def test_binary_not_found(self):
        assert binary_search([1, 3, 5, 7], 4) == -1

    def test_peak(self):
        idx = find_peak([1, 3, 5, 4, 2])
        assert idx == 2

    def test_rotated(self):
        assert search_rotated([4, 5, 6, 7, 0, 1, 2], 0) == 4


class TestGraph:
    def setup_method(self):
        self.g = Graph()
        for u, v in [("A","B"), ("A","C"), ("B","D"), ("C","D"), ("D","E")]:
            self.g.add_edge(u, v)

    def test_bfs(self):
        result = bfs(self.g, "A")
        assert result[0] == "A"
        assert set(result) == {"A", "B", "C", "D", "E"}

    def test_dfs(self):
        result = dfs(self.g, "A")
        assert result[0] == "A"
        assert set(result) == {"A", "B", "C", "D", "E"}

    def test_dijkstra(self):
        dist = dijkstra(self.g, "A")
        assert dist["A"] == 0
        assert dist["E"] == 3


class TestDP:
    def test_lcs(self):
        assert longest_common_subsequence("ABCBDAB", "BDCAB") == "BCAB"

    def test_knapsack(self):
        assert knapsack_01([2, 3, 4, 5], [3, 4, 5, 6], 5) == 7

    def test_coin_change(self):
        assert coin_change([1, 5, 10, 25], 30) == 2

    def test_lis(self):
        assert longest_increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18]) == 4

    def test_edit_distance(self):
        assert edit_distance("kitten", "sitting") == 3
