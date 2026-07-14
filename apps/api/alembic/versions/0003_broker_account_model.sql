-- Phase 7 broker account model reference migration.
-- This is a schema reference for review. Executable Alembic Python migrations
-- will be generated in the database foundation milestone.

CREATE TABLE broker_accounts (
    id VARCHAR(36) PRIMARY KEY,
    tenant_id VARCHAR(36) NOT NULL REFERENCES tenants(id),
    user_id VARCHAR(36) NOT NULL REFERENCES users(id),
    broker_name VARCHAR(80) NOT NULL,
    client_id VARCHAR(120) NOT NULL,
    status VARCHAR(30) NOT NULL DEFAULT 'disconnected',
    last_login_at TIMESTAMPTZ,
    last_health_check_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    deleted_at TIMESTAMPTZ,
    CONSTRAINT uq_broker_accounts_user_broker_client UNIQUE (user_id, broker_name, client_id)
);

CREATE INDEX ix_broker_accounts_tenant_id ON broker_accounts(tenant_id);
CREATE INDEX ix_broker_accounts_user_id ON broker_accounts(user_id);
CREATE INDEX ix_broker_accounts_broker_name ON broker_accounts(broker_name);
CREATE INDEX ix_broker_accounts_status ON broker_accounts(status);

CREATE TABLE broker_tokens (
    id VARCHAR(36) PRIMARY KEY,
    broker_account_id VARCHAR(36) NOT NULL REFERENCES broker_accounts(id),
    encrypted_api_key TEXT,
    encrypted_access_token TEXT,
    encrypted_refresh_token TEXT,
    token_fingerprint VARCHAR(128),
    expires_at TIMESTAMPTZ,
    rotated_at TIMESTAMPTZ,
    revoked_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX ix_broker_tokens_broker_account_id ON broker_tokens(broker_account_id);
CREATE INDEX ix_broker_tokens_expires_at ON broker_tokens(expires_at);

CREATE TABLE broker_logs (
    id VARCHAR(36) PRIMARY KEY,
    tenant_id VARCHAR(36) NOT NULL REFERENCES tenants(id),
    user_id VARCHAR(36) NOT NULL REFERENCES users(id),
    broker_account_id VARCHAR(36) REFERENCES broker_accounts(id),
    broker_name VARCHAR(80) NOT NULL,
    event_type VARCHAR(80) NOT NULL,
    status VARCHAR(30) NOT NULL,
    message TEXT NOT NULL,
    correlation_id VARCHAR(120),
    metadata_json TEXT NOT NULL DEFAULT '{}',
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX ix_broker_logs_tenant_id ON broker_logs(tenant_id);
CREATE INDEX ix_broker_logs_user_id ON broker_logs(user_id);
CREATE INDEX ix_broker_logs_broker_account_id ON broker_logs(broker_account_id);
CREATE INDEX ix_broker_logs_created_at ON broker_logs(created_at);

