"""Tests for OOP exercises."""
import pytest
from exercises.oop_basics import BankAccount, TodoList
from exercises.oop_inheritance import Circle, Rectangle, Square, ShapeCollection
from exercises.design_patterns import DatabaseConnection, NotificationFactory, EventEmitter


class TestBankAccount:
    def test_deposit(self):
        acc = BankAccount("Alice", 100)
        assert acc.deposit(50) == 150

    def test_withdraw(self):
        acc = BankAccount("Bob", 100)
        assert acc.withdraw(30) == 70

    def test_insufficient(self):
        acc = BankAccount("Test", 50)
        with pytest.raises(ValueError):
            acc.withdraw(100)

    def test_negative_deposit(self):
        acc = BankAccount("Test")
        with pytest.raises(ValueError):
            acc.deposit(-10)


class TestTodoList:
    def test_add_complete(self):
        todo = TodoList()
        task = todo.add("Test task", priority=5)
        assert todo.count == 1
        assert todo.complete(task["id"])
        assert len(todo.pending()) == 0


class TestShapes:
    def test_circle(self):
        c = Circle(5)
        assert abs(c.area() - 78.54) < 0.01

    def test_rectangle(self):
        r = Rectangle(3, 4)
        assert r.area() == 12

    def test_square_is_rectangle(self):
        s = Square(5)
        assert isinstance(s, Rectangle)
        assert s.area() == 25

    def test_collection(self):
        coll = ShapeCollection()
        coll.add(Circle(1))
        coll.add(Rectangle(2, 3))
        coll.add(Square(4))
        assert coll.largest().area() == 16


class TestSingleton:
    def test_same_instance(self):
        db1 = DatabaseConnection("h1")
        db2 = DatabaseConnection("h2")
        assert db1 is db2


class TestFactory:
    def test_create(self):
        n = NotificationFactory.create("email")
        assert "Email" in n.send("hi")

    def test_unknown(self):
        with pytest.raises(ValueError):
            NotificationFactory.create("fax")


class TestEventEmitter:
    def test_emit(self):
        emitter = EventEmitter()
        results = []
        emitter.on("click", lambda x: results.append(x))
        emitter.emit("click", "btn1")
        assert results == ["btn1"]
