
from pydantic import BaseModel, EmailStr, Field


class UserRegistration(BaseModel):
    full_name: str = Field(min_length=2, max_length=100)

    email: EmailStr

    password: str = Field(min_length=8)

    account_type: str = Field(
        default="entrepreneur",
        pattern="^(entrepreneur|business_owner|supplier)$"
    )
