"""Tests for number theory."""
from exercises.number_theory import (
    is_prime, sieve_of_eratosthenes, gcd, lcm,
    prime_factors, is_perfect_number
)


class TestIsPrime:
    def test_primes(self):
        assert is_prime(2)
        assert is_prime(17)
        assert is_prime(97)

    def test_not_prime(self):
        assert not is_prime(0)
        assert not is_prime(1)
        assert not is_prime(15)


class TestSieve:
    def test_small(self):
        assert sieve_of_eratosthenes(20) == [2, 3, 5, 7, 11, 13, 17, 19]

    def test_edge(self):
        assert sieve_of_eratosthenes(1) == []


class TestGCD:
    def test_basic(self):
        assert gcd(12, 8) == 4
        assert gcd(7, 13) == 1


class TestLCM:
    def test_basic(self):
        assert lcm(4, 6) == 12


class TestPrimeFactors:
    def test_composite(self):
        assert prime_factors(60) == [2, 2, 3, 5]

    def test_prime(self):
        assert prime_factors(13) == [13]


class TestPerfectNumber:
    def test_six(self):
        assert is_perfect_number(6)

    def test_not_perfect(self):
        assert not is_perfect_number(10)
