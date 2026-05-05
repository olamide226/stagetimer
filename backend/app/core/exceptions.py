"""Custom exceptions for the application."""


class AppException(Exception):
    """Base exception for application errors."""

    def __init__(self, message: str, status_code: int = 500):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)


class ValidationError(AppException):
    """Raised when validation fails."""

    def __init__(self, message: str):
        super().__init__(message, status_code=400)


class NotFoundError(AppException):
    """Raised when a resource is not found."""

    def __init__(self, message: str):
        super().__init__(message, status_code=404)


class UnauthorizedError(AppException):
    """Raised when authentication fails."""

    def __init__(self, message: str = "Unauthorized"):
        super().__init__(message, status_code=401)


class ForbiddenError(AppException):
    """Raised when authorization fails."""

    def __init__(self, message: str = "Forbidden"):
        super().__init__(message, status_code=403)


class UserAlreadyExistsError(AppException):
    """Raised when attempting to register a user with an existing email."""

    def __init__(self, message: str = "User already exists"):
        super().__init__(message, status_code=409)


class InvalidCredentialsError(AppException):
    """Raised when login credentials are invalid."""

    def __init__(self, message: str = "Invalid credentials"):
        super().__init__(message, status_code=401)


class TokenExpiredError(AppException):
    """Raised when a JWT token has expired."""

    def __init__(self, message: str = "Token has expired"):
        super().__init__(message, status_code=401)


class RoomNotFoundError(NotFoundError):
    """Raised when a room is not found."""

    def __init__(self, message: str = "Room not found"):
        super().__init__(message)
