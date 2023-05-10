"""Tests for trie."""
from exercises.trie import Trie


class TestTrie:
    def setup_method(self):
        self.t = Trie()
        for word in ["apple", "app", "application", "banana", "band"]:
            self.t.insert(word)

    def test_search(self):
        assert self.t.search("apple")
        assert self.t.search("app")
        assert not self.t.search("ap")

    def test_starts_with(self):
        assert self.t.starts_with("app")
        assert self.t.starts_with("ban")
        assert not self.t.starts_with("xyz")

    def test_autocomplete(self):
        results = self.t.autocomplete("app")
        assert "apple" in results
        assert "app" in results
        assert "application" in results

    def test_count_prefix(self):
        assert self.t.count_prefix("app") == 3
        assert self.t.count_prefix("ban") == 2
