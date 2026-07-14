# Phase 2 White Label Schema

## Tables

- `tenants`
- `tenant_branding`
- `themes`
- `feature_flags`
- `settings`

## Notes

- Tenant identity is resolved by domain or slug.
- Branding and theme records are configuration-driven.
- Feature flags are tenant-scoped.
- Settings are tenant-scoped key-value records.
- User records already include `tenant_id` from Phase 1.

## Reference Migration

See [0002_white_label_foundation.sql](../../apps/api/alembic/versions/0002_white_label_foundation.sql).

