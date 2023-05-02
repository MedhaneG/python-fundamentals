"""Tests for linked list."""
from exercises.linked_list import LinkedList


class TestLinkedList:
    def test_append(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.to_list() == [1, 2, 3]

    def test_prepend(self):
        ll = LinkedList()
        ll.prepend(1)
        ll.prepend(2)
        assert ll.to_list() == [2, 1]

    def test_delete(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.delete(2)
        assert ll.to_list() == [1, 3]

    def test_delete_head(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.delete(1)
        assert ll.to_list() == [2]

    def test_find(self):
        ll = LinkedList()
        ll.append(5)
        ll.append(10)
        assert ll.find(10)
        assert not ll.find(99)

    def test_reverse(self):
        ll = LinkedList()
        for i in range(5):
            ll.append(i)
        ll.reverse()
        assert ll.to_list() == [4, 3, 2, 1, 0]

    def test_size(self):
        ll = LinkedList()
        assert ll.size == 0
        ll.append(1)
        ll.append(2)
        assert ll.size == 2
