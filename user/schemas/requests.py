from typing import Annotated

from pydantic import AfterValidator, BaseModel, EmailStr, Field

BCRYPT_MAX_BYTES = 72


def check_password_bytes(password: str) -> str:
    # bcrypt counts bytes, not characters: a Cyrillic letter takes two
    if len(password.encode()) > BCRYPT_MAX_BYTES:
        raise ValueError(f"password must be at most {BCRYPT_MAX_BYTES} bytes")
    return password


# 50 = length of the email column in models/user.py
Email = Annotated[EmailStr, Field(max_length=50)]
Password = Annotated[str, AfterValidator(check_password_bytes)]


class UserRegister(BaseModel):
    email: Email
    password: Password


class UserLogin(BaseModel):
    email: Email
    password: Password


class UserUpdate(BaseModel):
    role: str | None = None
    is_active: bool | None = None
