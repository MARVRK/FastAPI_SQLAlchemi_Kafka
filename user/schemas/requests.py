from typing import Annotated, Literal

from pydantic import AfterValidator, BaseModel, EmailStr, Field

BCRYPT_MAX_BYTES = 72


def check_password_bytes(password: str) -> str:
    # bcrypt counts bytes, not characters: a Cyrillic letter takes two
    if len(password.encode()) > BCRYPT_MAX_BYTES:
        raise ValueError(f"password must be at most {BCRYPT_MAX_BYTES} bytes")
    return password

def check_min_symbols_password(password: str) -> str:
    if len(password) < 8:
        raise ValueError(f"password should contain minimum 8 symbols")
    return password

def lower_case_email(email: str) -> str:
    return email.lower()


# 50 = length of the email column in models/user.py
Email = Annotated[EmailStr, Field(max_length=50), AfterValidator(lower_case_email)]
Password = Annotated[str, AfterValidator(check_password_bytes)]
PasswordRegister= Annotated[str, AfterValidator(check_password_bytes), AfterValidator(check_min_symbols_password)]


class UserRegister(BaseModel):
    email: Email
    password: PasswordRegister


class UserLogin(BaseModel):
    email: Email
    password: Password


class UserUpdate(BaseModel):
    role: Literal["user", "admin"] | None = None
    is_active: bool | None = None

class RefreshTokenRequest(BaseModel):
    refresh_token: str
