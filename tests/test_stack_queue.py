"""Tests for stack and queue."""
from exercises.stack_queue import Stack, Queue, MinStack, balanced_brackets


class TestStack:
    def test_push_pop(self):
        s = Stack()
        s.push(1)
        s.push(2)
        assert s.pop() == 2
        assert s.pop() == 1

    def test_empty(self):
        s = Stack()
        assert s.is_empty
        assert s.pop() is None


class TestQueue:
    def test_fifo(self):
        q = Queue()
        q.enqueue("a")
        q.enqueue("b")
        assert q.dequeue() == "a"
        assert q.dequeue() == "b"

    def test_empty(self):
        q = Queue()
        assert q.is_empty
        assert q.dequeue() is None


class TestMinStack:
    def test_get_min(self):
        ms = MinStack()
        ms.push(5)
        ms.push(3)
        ms.push(7)
        assert ms.get_min() == 3
        ms.pop()
        assert ms.get_min() == 3
        ms.pop()
        assert ms.get_min() == 5


class TestBalancedBrackets:
    def test_balanced(self):
        assert balanced_brackets("()[]{}") is True
        assert balanced_brackets("{[()]}") is True

    def test_unbalanced(self):
        assert balanced_brackets("([)]") is False
        assert balanced_brackets("((") is False

    def test_empty(self):
        assert balanced_brackets("") is True
