-- Phase 2 white label foundation reference migration.
-- Alembic Python migrations will be generated when the database phase begins.

CREATE TABLE tenants (
    id VARCHAR(36) PRIMARY KEY,
    company_name VARCHAR(150) NOT NULL,
    slug VARCHAR(80) NOT NULL UNIQUE,
    domain VARCHAR(255) NOT NULL UNIQUE,
    support_email VARCHAR(255),
    support_phone VARCHAR(30),
    currency VARCHAR(10) NOT NULL DEFAULT 'INR',
    language VARCHAR(20) NOT NULL DEFAULT 'en',
    timezone VARCHAR(100) NOT NULL DEFAULT 'Asia/Kolkata',
    status VARCHAR(30) NOT NULL DEFAULT 'active',
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    deleted_at TIMESTAMPTZ
);

CREATE INDEX ix_tenants_slug ON tenants(slug);
CREATE INDEX ix_tenants_domain ON tenants(domain);

CREATE TABLE tenant_branding (
    id VARCHAR(36) PRIMARY KEY,
    tenant_id VARCHAR(36) NOT NULL UNIQUE REFERENCES tenants(id),
    app_name VARCHAR(150) NOT NULL,
    logo_url TEXT,
    favicon_url TEXT,
    primary_color VARCHAR(20) NOT NULL DEFAULT '#2563EB',
    secondary_color VARCHAR(20) NOT NULL DEFAULT '#06B6D4',
    accent_color VARCHAR(20) NOT NULL DEFAULT '#22C55E',
    login_background_url TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE themes (
    id VARCHAR(36) PRIMARY KEY,
    tenant_id VARCHAR(36) NOT NULL UNIQUE REFERENCES tenants(id),
    mode VARCHAR(20) NOT NULL DEFAULT 'dark',
    font_family VARCHAR(100) NOT NULL DEFAULT 'Inter',
    radius VARCHAR(20) NOT NULL DEFAULT '8px',
    design_tokens_json TEXT NOT NULL DEFAULT '{}',
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE feature_flags (
    id VARCHAR(36) PRIMARY KEY,
    tenant_id VARCHAR(36) NOT NULL REFERENCES tenants(id),
    name VARCHAR(100) NOT NULL,
    enabled BOOLEAN NOT NULL DEFAULT false,
    description TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT uq_feature_flags_tenant_name UNIQUE (tenant_id, name)
);

CREATE INDEX ix_feature_flags_tenant_id ON feature_flags(tenant_id);

CREATE TABLE settings (
    id VARCHAR(36) PRIMARY KEY,
    tenant_id VARCHAR(36) NOT NULL REFERENCES tenants(id),
    key VARCHAR(120) NOT NULL,
    value TEXT NOT NULL,
    type VARCHAR(30) NOT NULL DEFAULT 'string',
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT uq_settings_tenant_key UNIQUE (tenant_id, key)
);

CREATE INDEX ix_settings_tenant_id ON settings(tenant_id);
