from sqlalchemy.orm import Session

from apps.api.app.domain.tenant.repository import TenantRepository
from apps.api.app.domain.tenant.schemas import (
    BrandingRead,
    BrandingUpdateRequest,
    FeatureFlagRead,
    FeatureFlagUpdateRequest,
    TenantCreateRequest,
    TenantPublicConfig,
    TenantRead,
    ThemeRead,
    ThemeUpdateRequest,
)


class TenantError(Exception):
    def __init__(self, code: str, message: str) -> None:
        self.code = code
        self.message = message
        super().__init__(message)


class TenantService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.repository = TenantRepository(db)

    def create_tenant(self, request: TenantCreateRequest) -> TenantRead:
        if self.repository.get_tenant_by_slug(request.slug):
            raise TenantError("TENANT_SLUG_EXISTS", "Tenant slug already exists.")
        if self.repository.get_tenant_by_domain(request.domain):
            raise TenantError("TENANT_DOMAIN_EXISTS", "Tenant domain already exists.")

        tenant = self.repository.create_tenant(
            company_name=request.company_name,
            slug=request.slug,
            domain=request.domain,
            support_email=str(request.support_email) if request.support_email else None,
            support_phone=request.support_phone,
            currency=request.currency,
            language=request.language,
            timezone=request.timezone,
        )
        self.repository.upsert_branding(
            tenant_id=tenant.id,
            app_name=tenant.company_name,
            logo_url=None,
            favicon_url=None,
            primary_color="#2563EB",
            secondary_color="#06B6D4",
            accent_color="#22C55E",
            login_background_url=None,
        )
        self.repository.upsert_theme(
            tenant_id=tenant.id,
            mode="dark",
            font_family="Inter",
            radius="8px",
            design_tokens_json="{}",
        )
        self.repository.upsert_feature_flag(
            tenant_id=tenant.id,
            name="paperTrading",
            enabled=True,
            description="Enable paper trading",
        )
        self.repository.upsert_feature_flag(
            tenant_id=tenant.id,
            name="realTrading",
            enabled=False,
            description="Enable live trading",
        )
        self.db.commit()
        return TenantRead.model_validate(tenant)

    def update_branding(self, tenant_id: str, request: BrandingUpdateRequest) -> BrandingRead:
        self._require_tenant(tenant_id)
        branding = self.repository.upsert_branding(tenant_id=tenant_id, **request.model_dump())
        self.db.commit()
        return BrandingRead.model_validate(branding)

    def update_theme(self, tenant_id: str, request: ThemeUpdateRequest) -> ThemeRead:
        self._require_tenant(tenant_id)
        theme = self.repository.upsert_theme(tenant_id=tenant_id, **request.model_dump())
        self.db.commit()
        return ThemeRead.model_validate(theme)

    def update_feature_flag(
        self,
        tenant_id: str,
        request: FeatureFlagUpdateRequest,
    ) -> FeatureFlagRead:
        self._require_tenant(tenant_id)
        flag = self.repository.upsert_feature_flag(tenant_id=tenant_id, **request.model_dump())
        self.db.commit()
        return FeatureFlagRead.model_validate(flag)

    def public_config_by_domain(self, domain: str) -> TenantPublicConfig:
        tenant = self.repository.get_tenant_by_domain(domain)
        if tenant is None:
            raise TenantError("TENANT_NOT_FOUND", "Tenant was not found.")
        branding = self.repository.get_branding(tenant.id)
        theme = self.repository.get_theme(tenant.id)
        if branding is None or theme is None:
            raise TenantError("TENANT_CONFIG_INCOMPLETE", "Tenant configuration is incomplete.")
        return TenantPublicConfig(
            tenant=TenantRead.model_validate(tenant),
            branding=BrandingRead.model_validate(branding),
            theme=ThemeRead.model_validate(theme),
            feature_flags=[
                FeatureFlagRead.model_validate(flag)
                for flag in self.repository.list_feature_flags(tenant.id)
            ],
        )

    def _require_tenant(self, tenant_id: str) -> None:
        if self.repository.get_tenant_by_id(tenant_id) is None:
            raise TenantError("TENANT_NOT_FOUND", "Tenant was not found.")
