from pydantic import BaseModel, ConfigDict, EmailStr, Field


class RegisterRequest(BaseModel):
    full_name: str = Field(min_length=2, max_length=150)
    email: EmailStr
    password: str = Field(min_length=12, max_length=128)
    tenant_id: str = Field(min_length=1)
    phone: str | None = None
    timezone: str = "Asia/Kolkata"
    language: str = "en"


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class RefreshRequest(BaseModel):
    refresh_token: str


class LogoutRequest(BaseModel):
    refresh_token: str


class TokenPair(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"  # noqa: S105 - OAuth token scheme, not a credential.
    expires_in_seconds: int


class UserRead(BaseModel):
    id: str
    full_name: str
    email: str
    tenant_id: str
    role_id: str
    status: str
    timezone: str
    language: str

    model_config = ConfigDict(from_attributes=True)
