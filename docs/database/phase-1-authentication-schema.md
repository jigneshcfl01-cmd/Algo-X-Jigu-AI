# Phase 1 Authentication Schema

## Tables

- `users`
- `roles`
- `sessions`
- `refresh_tokens`

## Notes

- User records are tenant-aware through `tenant_id`.
- Passwords are stored as Argon2id hashes.
- Refresh tokens are tracked server-side by JWT ID.
- Sessions and refresh tokens support revocation.
- Future phases will add explicit permissions, tenant tables, audit logs, and row-level isolation.

## Reference Migration

See [0001_auth_foundation.sql](../../apps/api/alembic/versions/0001_auth_foundation.sql).

