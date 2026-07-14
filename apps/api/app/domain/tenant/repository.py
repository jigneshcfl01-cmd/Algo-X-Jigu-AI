from sqlalchemy import select
from sqlalchemy.orm import Session

from apps.api.app.domain.tenant.models import FeatureFlag, Tenant, TenantBranding, Theme


class TenantRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_tenant_by_id(self, tenant_id: str) -> Tenant | None:
        return self.db.get(Tenant, tenant_id)

    def get_tenant_by_slug(self, slug: str) -> Tenant | None:
        return self.db.scalar(select(Tenant).where(Tenant.slug == slug))

    def get_tenant_by_domain(self, domain: str) -> Tenant | None:
        return self.db.scalar(select(Tenant).where(Tenant.domain == domain.lower()))

    def create_tenant(
        self,
        *,
        company_name: str,
        slug: str,
        domain: str,
        support_email: str | None,
        support_phone: str | None,
        currency: str,
        language: str,
        timezone: str,
    ) -> Tenant:
        tenant = Tenant(
            company_name=company_name,
            slug=slug,
            domain=domain.lower(),
            support_email=support_email,
            support_phone=support_phone,
            currency=currency,
            language=language,
            timezone=timezone,
        )
        self.db.add(tenant)
        self.db.flush()
        return tenant

    def get_branding(self, tenant_id: str) -> TenantBranding | None:
        return self.db.scalar(select(TenantBranding).where(TenantBranding.tenant_id == tenant_id))

    def upsert_branding(
        self,
        *,
        tenant_id: str,
        app_name: str,
        logo_url: str | None,
        favicon_url: str | None,
        primary_color: str,
        secondary_color: str,
        accent_color: str,
        login_background_url: str | None,
    ) -> TenantBranding:
        branding = self.get_branding(tenant_id)
        if branding is None:
            branding = TenantBranding(tenant_id=tenant_id, app_name=app_name)
            self.db.add(branding)
        branding.app_name = app_name
        branding.logo_url = logo_url
        branding.favicon_url = favicon_url
        branding.primary_color = primary_color
        branding.secondary_color = secondary_color
        branding.accent_color = accent_color
        branding.login_background_url = login_background_url
        self.db.flush()
        return branding

    def get_theme(self, tenant_id: str) -> Theme | None:
        return self.db.scalar(select(Theme).where(Theme.tenant_id == tenant_id))

    def upsert_theme(
        self,
        *,
        tenant_id: str,
        mode: str,
        font_family: str,
        radius: str,
        design_tokens_json: str,
    ) -> Theme:
        theme = self.get_theme(tenant_id)
        if theme is None:
            theme = Theme(tenant_id=tenant_id)
            self.db.add(theme)
        theme.mode = mode
        theme.font_family = font_family
        theme.radius = radius
        theme.design_tokens_json = design_tokens_json
        self.db.flush()
        return theme

    def list_feature_flags(self, tenant_id: str) -> list[FeatureFlag]:
        return list(self.db.scalars(select(FeatureFlag).where(FeatureFlag.tenant_id == tenant_id)))

    def upsert_feature_flag(
        self,
        *,
        tenant_id: str,
        name: str,
        enabled: bool,
        description: str | None,
    ) -> FeatureFlag:
        flag = self.db.scalar(
            select(FeatureFlag).where(
                FeatureFlag.tenant_id == tenant_id,
                FeatureFlag.name == name,
            )
        )
        if flag is None:
            flag = FeatureFlag(tenant_id=tenant_id, name=name)
            self.db.add(flag)
        flag.enabled = enabled
        flag.description = description
        self.db.flush()
        return flag
