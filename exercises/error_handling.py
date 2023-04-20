"""Error handling patterns."""
from typing import Optional, Tuple


def safe_int(value, default: int = 0) -> int:
    """Safely convert to int."""
    try:
        return int(value)
    except (ValueError, TypeError):
        return default


def safe_divide(a: float, b: float) -> Tuple[Optional[float], Optional[str]]:
    """Division returning (result, error)."""
    if b == 0:
        return None, "Division by zero"
    return a / b, None


class Result:
    """Result type for error handling without exceptions."""

    def __init__(self, value=None, error=None):
        self._value = value
        self._error = error

    @classmethod
    def ok(cls, value):
        return cls(value=value)

    @classmethod
    def err(cls, error):
        return cls(error=error)

    @property
    def is_ok(self):
        return self._error is None

    @property
    def is_err(self):
        return self._error is not None

    def unwrap(self):
        if self.is_err:
            raise ValueError(f"Unwrap on Err: {self._error}")
        return self._value

    def unwrap_or(self, default):
        return self._value if self.is_ok else default

    def map(self, func):
        if self.is_ok:
            try:
                return Result.ok(func(self._value))
            except Exception as e:
                return Result.err(str(e))
        return self

    def __repr__(self):
        return f"Ok({self._value})" if self.is_ok else f"Err({self._error})"
