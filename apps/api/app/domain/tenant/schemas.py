from pydantic import BaseModel, ConfigDict, EmailStr, Field


class TenantCreateRequest(BaseModel):
    company_name: str = Field(min_length=2, max_length=150)
    slug: str = Field(min_length=2, max_length=80, pattern=r"^[a-z0-9-]+$")
    domain: str = Field(min_length=3, max_length=255)
    support_email: EmailStr | None = None
    support_phone: str | None = None
    currency: str = "INR"
    language: str = "en"
    timezone: str = "Asia/Kolkata"


class BrandingUpdateRequest(BaseModel):
    app_name: str = Field(min_length=2, max_length=150)
    logo_url: str | None = None
    favicon_url: str | None = None
    primary_color: str = Field(default="#2563EB", pattern=r"^#[0-9A-Fa-f]{6}$")
    secondary_color: str = Field(default="#06B6D4", pattern=r"^#[0-9A-Fa-f]{6}$")
    accent_color: str = Field(default="#22C55E", pattern=r"^#[0-9A-Fa-f]{6}$")
    login_background_url: str | None = None


class ThemeUpdateRequest(BaseModel):
    mode: str = "dark"
    font_family: str = "Inter"
    radius: str = "8px"
    design_tokens_json: str = "{}"


class FeatureFlagUpdateRequest(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    enabled: bool
    description: str | None = None


class TenantRead(BaseModel):
    id: str
    company_name: str
    slug: str
    domain: str
    support_email: str | None
    support_phone: str | None
    currency: str
    language: str
    timezone: str
    status: str

    model_config = ConfigDict(from_attributes=True)


class BrandingRead(BaseModel):
    app_name: str
    logo_url: str | None
    favicon_url: str | None
    primary_color: str
    secondary_color: str
    accent_color: str
    login_background_url: str | None

    model_config = ConfigDict(from_attributes=True)


class ThemeRead(BaseModel):
    mode: str
    font_family: str
    radius: str
    design_tokens_json: str

    model_config = ConfigDict(from_attributes=True)


class FeatureFlagRead(BaseModel):
    name: str
    enabled: bool
    description: str | None

    model_config = ConfigDict(from_attributes=True)


class TenantPublicConfig(BaseModel):
    tenant: TenantRead
    branding: BrandingRead
    theme: ThemeRead
    feature_flags: list[FeatureFlagRead]
