"""Tests for hash table."""
from exercises.hash_table import HashTable


class TestHashTable:
    def test_put_get(self):
        ht = HashTable()
        ht.put("name", "Alice")
        assert ht.get("name") == "Alice"

    def test_overwrite(self):
        ht = HashTable()
        ht.put("x", 1)
        ht.put("x", 2)
        assert ht.get("x") == 2
        assert ht.size == 1

    def test_delete(self):
        ht = HashTable()
        ht.put("a", 1)
        assert ht.delete("a")
        assert ht.get("a") is None

    def test_contains(self):
        ht = HashTable()
        ht.put("key", "val")
        assert ht.contains("key")
        assert not ht.contains("nope")

    def test_resize(self):
        ht = HashTable(4)
        for i in range(20):
            ht.put(f"key{i}", i)
        assert ht.size == 20
        assert ht.get("key15") == 15
