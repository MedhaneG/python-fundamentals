"""Basic OOP exercises."""
from typing import List
from datetime import datetime


class BankAccount:
    """Bank account with transaction history."""

    def __init__(self, owner: str, balance: float = 0.0):
        self.owner = owner
        self._balance = balance
        self._transactions: List[dict] = []

    @property
    def balance(self) -> float:
        return self._balance

    def deposit(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self._balance += amount
        self._transactions.append({"type": "deposit", "amount": amount, "ts": datetime.now().isoformat()})
        return self._balance

    def withdraw(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount
        self._transactions.append({"type": "withdrawal", "amount": amount, "ts": datetime.now().isoformat()})
        return self._balance

    def get_statement(self) -> List[dict]:
        return self._transactions.copy()

    def __repr__(self):
        return f"BankAccount(owner=\'{self.owner}\', balance={self._balance:.2f})"


class TodoList:
    """Simple task manager."""

    def __init__(self):
        self._tasks = []
        self._next_id = 1

    def add(self, title: str, priority: int = 0) -> dict:
        task = {"id": self._next_id, "title": title, "priority": priority, "done": False}
        self._tasks.append(task)
        self._next_id += 1
        return task

    def complete(self, task_id: int) -> bool:
        for t in self._tasks:
            if t["id"] == task_id:
                t["done"] = True
                return True
        return False

    def pending(self) -> List[dict]:
        return sorted([t for t in self._tasks if not t["done"]], key=lambda x: -x["priority"])

    @property
    def count(self) -> int:
        return len(self._tasks)
