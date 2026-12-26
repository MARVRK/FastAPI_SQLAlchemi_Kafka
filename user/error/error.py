class UserNotFound(Exception):
    code = "USER_NOT_FOUND"

    def __init__(self):
        self.message = "User not found"
        super().__init__(self.message)


class NoFieldsToUpdate(Exception):
    code = "NO_FIELDS_TO_UPDATE"

    def __init__(self):
        self.message = "Request has no fields to update"
        super().__init__(self.message)


class UserIsNotActive(Exception):
    code = "USER_ACCESS_BLOCKED"
    def __init__(self):
        self.message ="User rights were revoked"
        super().__init__(self.message)


class AuthError(Exception):
    """Base for all 401 errors raised by the service. Raise a subclass, not this one."""

    code = "AUTH_ERROR"
    message = "Authentication failed"

    def __init__(self):
        super().__init__(self.message)


class InvalidCredentials(AuthError):
    code = "INVALID_CREDENTIALS"
    message = "Invalid email or password"


class InvalidRefreshToken(AuthError):
    code = "INVALID_REFRESH_TOKEN"
    message = "Invalid or revoked refresh token"


class RefreshTokenExpired(AuthError):
    code = "REFRESH_TOKEN_EXPIRED"
    message = "Refresh token expired"

