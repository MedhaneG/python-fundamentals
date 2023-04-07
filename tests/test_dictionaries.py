"""Tests for dictionary exercises."""
from exercises.dictionaries import (
    invert_dict, merge_dicts, group_by, deep_get, word_frequency
)


class TestInvertDict:
    def test_simple(self):
        assert invert_dict({"a": 1, "b": 2}) == {1: "a", 2: "b"}


class TestMergeDicts:
    def test_two(self):
        assert merge_dicts({"a": 1}, {"b": 2}) == {"a": 1, "b": 2}

    def test_override(self):
        assert merge_dicts({"a": 1}, {"a": 2}) == {"a": 2}


class TestGroupBy:
    def test_group(self):
        items = [{"name": "a", "t": "x"}, {"name": "b", "t": "x"}, {"name": "c", "t": "y"}]
        result = group_by(items, "t")
        assert len(result["x"]) == 2
        assert len(result["y"]) == 1


class TestDeepGet:
    def test_nested(self):
        d = {"a": {"b": {"c": 42}}}
        assert deep_get(d, "a.b.c") == 42

    def test_missing(self):
        assert deep_get({"a": 1}, "b.c", "default") == "default"


class TestWordFrequency:
    def test_simple(self):
        result = word_frequency("the cat sat on the mat")
        assert result["the"] == 2
        assert result["cat"] == 1
