"""Custom exception hierarchy."""


class AppError(Exception):
    """Base application error."""
    def __init__(self, message: str, code: str = "UNKNOWN"):
        self.message = message
        self.code = code
        super().__init__(message)


class ValidationError(AppError):
    def __init__(self, field: str, message: str):
        self.field = field
        super().__init__(f"{field}: {message}", "VALIDATION_ERROR")


class NotFoundError(AppError):
    def __init__(self, resource: str, id):
        self.resource = resource
        self.identifier = id
        super().__init__(f"{resource} '{id}' not found", "NOT_FOUND")


class AuthError(AppError):
    def __init__(self, msg="Authentication required"):
        super().__init__(msg, "AUTH_ERROR")


class RateLimitError(AppError):
    def __init__(self, retry_after: int = 60):
        self.retry_after = retry_after
        super().__init__(f"Rate limited. Retry in {retry_after}s", "RATE_LIMIT")
