"""Tests for string exercises."""
import pytest
from exercises.strings import (
    reverse_string, is_palindrome, count_vowels,
    caesar_cipher, most_frequent_char
)


class TestReverseString:
    def test_simple(self):
        assert reverse_string("hello") == "olleh"

    def test_empty(self):
        assert reverse_string("") == ""

    def test_single_char(self):
        assert reverse_string("a") == "a"


class TestIsPalindrome:
    def test_true(self):
        assert is_palindrome("racecar") is True

    def test_with_spaces(self):
        assert is_palindrome("nurses run") is True

    def test_false(self):
        assert is_palindrome("hello") is False

    def test_case_insensitive(self):
        assert is_palindrome("Racecar") is True


class TestCountVowels:
    def test_mixed(self):
        assert count_vowels("hello") == 2

    def test_all_vowels(self):
        assert count_vowels("aeiou") == 5

    def test_no_vowels(self):
        assert count_vowels("xyz") == 0


class TestCaesarCipher:
    def test_shift_one(self):
        assert caesar_cipher("abc", 1) == "bcd"

    def test_wrap(self):
        assert caesar_cipher("xyz", 3) == "abc"

    def test_preserves_non_alpha(self):
        assert caesar_cipher("Hello, World!", 1) == "Ifmmp, Xpsme!"


class TestMostFrequentChar:
    def test_simple(self):
        assert most_frequent_char("aabbc") == "a"

    def test_empty(self):
        assert most_frequent_char("") == ""
