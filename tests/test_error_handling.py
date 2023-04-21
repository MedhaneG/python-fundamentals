"""Tests for error handling."""
import pytest
from exercises.exceptions import ValidationError, NotFoundError, AppError
from exercises.error_handling import safe_int, safe_divide, Result


class TestSafeInt:
    def test_valid(self):
        assert safe_int("42") == 42

    def test_invalid(self):
        assert safe_int("abc", -1) == -1

    def test_none(self):
        assert safe_int(None) == 0


class TestSafeDivide:
    def test_normal(self):
        result, err = safe_divide(10, 2)
        assert result == 5.0 and err is None

    def test_zero(self):
        result, err = safe_divide(10, 0)
        assert result is None and err is not None


class TestResult:
    def test_ok(self):
        r = Result.ok(42)
        assert r.is_ok
        assert r.unwrap() == 42

    def test_err(self):
        r = Result.err("oops")
        assert r.is_err
        assert r.unwrap_or(0) == 0

    def test_map(self):
        r = Result.ok(5).map(lambda x: x * 2)
        assert r.unwrap() == 10

    def test_unwrap_err_raises(self):
        with pytest.raises(ValueError):
            Result.err("fail").unwrap()


class TestExceptions:
    def test_validation_error(self):
        with pytest.raises(ValidationError) as exc:
            raise ValidationError("email", "invalid format")
        assert exc.value.code == "VALIDATION_ERROR"

    def test_not_found(self):
        with pytest.raises(NotFoundError):
            raise NotFoundError("User", 123)
