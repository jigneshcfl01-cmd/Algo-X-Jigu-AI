# Phase 7: Broker Account Model Plan

## Objective

Define the broker account and encrypted token data model for future broker credential persistence.

This phase is a schema planning and review phase only. It does not introduce runtime persistence, credential storage, broker login, or live order execution.

## Tables

- `broker_accounts`
- `broker_tokens`
- `broker_logs`

## Ownership Model

Every broker account is scoped to:

- `tenant_id`
- `user_id`
- `broker_name`
- `client_id`

This supports:

- Multiple broker accounts per user
- Multiple Dhan accounts for one user
- Multiple brokers for one user
- Tenant-level isolation
- Future broker switching without strategy changes

## Security Rules

Broker secrets must never be stored in plaintext.

Allowed secret fields:

- `encrypted_api_key`
- `encrypted_access_token`
- `encrypted_refresh_token`

Disallowed secret fields:

- `api_key`
- `access_token`
- `refresh_token`
- `password`
- `secret`

`token_fingerprint` may store a non-reversible fingerprint for lookup, audit, or rotation checks.

## Broker Account Fields

| Column | Purpose |
| --- | --- |
| `id` | Broker account primary key |
| `tenant_id` | White-label tenant owner |
| `user_id` | User owner |
| `broker_name` | Provider key, such as `dhan` |
| `client_id` | Broker client/account identifier |
| `status` | `connected`, `disconnected`, `expired`, or `revoked` |
| `last_login_at` | Last successful broker session time |
| `last_health_check_at` | Last broker health check time |
| `created_at` | Creation timestamp |
| `updated_at` | Update timestamp |
| `deleted_at` | Soft delete timestamp |

## Broker Token Fields

| Column | Purpose |
| --- | --- |
| `id` | Token record primary key |
| `broker_account_id` | Broker account owner |
| `encrypted_api_key` | Encrypted API key |
| `encrypted_access_token` | Encrypted access token |
| `encrypted_refresh_token` | Encrypted refresh token, if provider supports it |
| `token_fingerprint` | Non-reversible lookup fingerprint |
| `expires_at` | Token expiration time |
| `rotated_at` | Last rotation time |
| `revoked_at` | Revocation time |
| `created_at` | Creation timestamp |
| `updated_at` | Update timestamp |

## Broker Logs

Broker logs capture provider-level lifecycle events without storing secrets.

Examples:

- Broker connected
- Broker disconnected
- Broker token expired
- Broker health check failed
- Broker session refreshed
- Broker circuit breaker opened

## Reference Migration

See [0003_broker_account_model.sql](../../apps/api/alembic/versions/0003_broker_account_model.sql).

## Acceptance Criteria

- Broker account ownership is tenant-aware and user-aware.
- Multiple accounts per user are supported.
- Encrypted token fields are defined.
- Plaintext token fields are not defined.
- Broker logs do not store credentials.
- Dhan and future brokers can use the same model.

