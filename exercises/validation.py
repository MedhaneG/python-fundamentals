"""Data validation module."""
import re
from typing import Any, Dict, List, Optional, Callable


class Validator:
    """Chainable validator."""

    def __init__(self, value: Any, field: str = "value"):
        self._value = value
        self._field = field
        self._errors: List[str] = []

    @property
    def is_valid(self) -> bool:
        return len(self._errors) == 0

    @property
    def errors(self) -> List[str]:
        return self._errors.copy()

    def required(self):
        if self._value is None or self._value == "":
            self._errors.append(f"{self._field} is required")
        return self

    def min_length(self, n: int):
        if isinstance(self._value, str) and len(self._value) < n:
            self._errors.append(f"{self._field} must be at least {n} characters")
        return self

    def max_length(self, n: int):
        if isinstance(self._value, str) and len(self._value) > n:
            self._errors.append(f"{self._field} must be at most {n} characters")
        return self

    def matches(self, pattern: str, msg: str = "invalid format"):
        if isinstance(self._value, str) and not re.match(pattern, self._value):
            self._errors.append(f"{self._field}: {msg}")
        return self

    def in_range(self, lo, hi):
        if self._value is not None and not (lo <= self._value <= hi):
            self._errors.append(f"{self._field} must be between {lo} and {hi}")
        return self

    def custom(self, fn: Callable[[Any], bool], msg: str):
        if not fn(self._value):
            self._errors.append(f"{self._field}: {msg}")
        return self


def validate_email(email: str) -> bool:
    """Basic email validation."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def validate_password(password: str) -> Dict[str, bool]:
    """Check password strength criteria."""
    return {
        "min_length": len(password) >= 8,
        "has_upper": bool(re.search(r'[A-Z]', password)),
        "has_lower": bool(re.search(r'[a-z]', password)),
        "has_digit": bool(re.search(r'\d', password)),
        "has_special": bool(re.search(r'[!@#$%^&*(),.?]', password)),
    }
