# import pytest
# from pydantic import ValidationError, BaseModel

# class UserSchema(BaseModel):
#     id: int
#     name: str
#     email: str

# print(UserSchema.__annotations__)

# def test_user_schema():
#     data = {
#         "id": 1,
#         "name": "Tisha",
#         "email": "tisha@test.com"
#     }

#     try:

#         UserSchema(**data)
#     except ValidationError:
#         pytest.fail("Schema validation failed")


import pytest
import re
from pydantic import BaseModel, Field, field_validator, ValidationError


class UserSchema(BaseModel):
    id: int = Field(gt=0, lt=100)
    name: str
    email: str = Field(pattern=r"^[\w.-]+@[\w.-]+\.\w+$")
    phone: str = Field(pattern=r"^\d{10}$")
    pincode: str = Field(pattern=r"^\d{6}$")
    username: str = Field(pattern=r"^[a-zA-Z0-9_]{3,20}$")

    # ❗ No regex here (because lookahead not supported)
    password: str

    @field_validator("phone")
    def validate_phone(cls, value):
        cleaned = re.sub(r"\D", "", value)
        if len(cleaned) != 10:
            raise ValueError("Invalid phone number")
        return cleaned

    @field_validator("password")
    def validate_password(cls, v):
        if len(v) < 8:
            raise ValueError("Minimum 8 characters required")

        if not re.search(r"[A-Z]", v):
            raise ValueError("Must contain uppercase letter")

        if not re.search(r"\d", v):
            raise ValueError("Must contain digit")

        return v

    @field_validator("email")
    def validate_email(cls, value):
        if "@" not in value:
            raise ValueError("Invalid email")
        return value


# 🔍 Debug (optional)
print(UserSchema.__annotations__)


# ✅ Test: Valid Data (should PASS)
def test_valid_user():
    user = {
        "id": 1,
        "name": "Ram",
        "email": "ram@test.com",
        "phone": "1234567890",
        "pincode": "123456",
        "username": "Ram123",
        "password": "Password1"
    }

    user_obj = UserSchema(**user)

    assert user_obj.id == 1
    assert user_obj.email == "ram@test.com"


# ❌ Test: Invalid Password (should FAIL)
def test_invalid_password():
    user = {
        "id": 1,
        "name": "Ram",
        "email": "ram@test.com",
        "phone": "1234567890",
        "pincode": "123456",
        "username": "Ram123",
        "password": "weak"
    }

    with pytest.raises(ValidationError):
        UserSchema(**user)


# ❌ Test: Invalid Email
def test_invalid_email():
    user = {
        "id": 1,
        "name": "Ram",
        "email": "ram.com",
        "phone": "1234567890",
        "pincode": "123456",
        "username": "Ram123",
        "password": "Password1"
    }

    with pytest.raises(ValidationError):
        UserSchema(**user)


# ❌ Test: Invalid Phone
def test_invalid_phone():
    user = {
        "id": 1,
        "name": "Ram",
        "email": "ram@test.com",
        "phone": "12345",  # invalid
        "pincode": "123456",
        "username": "Ram123",
        "password": "Password1"
    }

    with pytest.raises(ValidationError):
        UserSchema(**user)