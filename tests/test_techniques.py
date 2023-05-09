"""Tests for algorithm techniques."""
from exercises.bit_manipulation import count_bits, is_power_of_two, single_number
from exercises.two_pointers import two_sum_sorted, container_most_water, three_sum


class TestBits:
    def test_count(self):
        assert count_bits(7) == 3  # 111
        assert count_bits(8) == 1  # 1000

    def test_power_of_two(self):
        assert is_power_of_two(16)
        assert not is_power_of_two(15)

    def test_single(self):
        assert single_number([2, 1, 2, 3, 1]) == 3


class TestTwoPointers:
    def test_two_sum(self):
        assert two_sum_sorted([1, 2, 3, 4, 5], 9) == (3, 4)

    def test_container(self):
        assert container_most_water([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49

    def test_three_sum(self):
        result = three_sum([-1, 0, 1, 2, -1, -4])
        assert [-1, -1, 2] in result
        assert [-1, 0, 1] in result
