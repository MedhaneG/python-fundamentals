"""Design pattern implementations."""
from abc import ABC, abstractmethod
from typing import Dict, List, Callable


class DatabaseConnection:
    """Singleton pattern."""
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self, host="localhost", port=5432):
        if not self._initialized:
            self.host = host
            self.port = port
            self._connected = False
            self._initialized = True

    def connect(self):
        self._connected = True
        return f"Connected to {self.host}:{self.port}"

    @property
    def is_connected(self):
        return self._connected


class Notification(ABC):
    @abstractmethod
    def send(self, msg: str) -> str:
        pass


class EmailNotification(Notification):
    def send(self, msg): return f"Email: {msg}"


class SMSNotification(Notification):
    def send(self, msg): return f"SMS: {msg}"


class PushNotification(Notification):
    def send(self, msg): return f"Push: {msg}"


class NotificationFactory:
    """Factory pattern."""
    _registry: Dict[str, type] = {
        "email": EmailNotification,
        "sms": SMSNotification,
        "push": PushNotification,
    }

    @classmethod
    def create(cls, channel: str) -> Notification:
        klass = cls._registry.get(channel)
        if not klass:
            raise ValueError(f"Unknown channel: {channel}")
        return klass()

    @classmethod
    def register(cls, name: str, klass: type):
        cls._registry[name] = klass


class EventEmitter:
    """Observer pattern."""

    def __init__(self):
        self._listeners: Dict[str, List[Callable]] = {}

    def on(self, event: str, cb: Callable):
        self._listeners.setdefault(event, []).append(cb)

    def off(self, event: str, cb: Callable):
        if event in self._listeners:
            self._listeners[event].remove(cb)

    def emit(self, event: str, *args, **kwargs):
        for cb in self._listeners.get(event, []):
            cb(*args, **kwargs)
