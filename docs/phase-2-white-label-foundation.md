# Phase 2: White Label Foundation

## Objective

Build the tenant and white-label configuration foundation so one deployment can support multiple branded tenants without code changes.

## Folder Structure

```text
apps/api/app/domain/tenant/
apps/api/app/interfaces/http/
apps/api/alembic/versions/
apps/web/lib/
apps/web/components/
docs/database/
```

## Files

- `apps/api/app/domain/tenant/models.py`
- `apps/api/app/domain/tenant/repository.py`
- `apps/api/app/domain/tenant/schemas.py`
- `apps/api/app/domain/tenant/service.py`
- `apps/api/app/interfaces/http/tenant_router.py`
- `apps/api/alembic/versions/0002_white_label_foundation.sql`
- `apps/web/lib/tenant-config.ts`
- `apps/web/components/white-label-shell.tsx`
- `tests/test_tenant_api.py`

## Database

Phase 2 defines:

- `tenants`
- `tenant_branding`
- `themes`
- `feature_flags`
- `settings`

## APIs

- `POST /api/v1/tenant`
- `GET /api/v1/tenant/public-config?domain=...`
- `PUT /api/v1/tenant/{tenant_id}/branding`
- `PUT /api/v1/tenant/{tenant_id}/theme`
- `PUT /api/v1/tenant/{tenant_id}/feature-flags`

## Backend

- Repository layer
- Service layer
- Tenant domain lookup
- Branding configuration
- Theme configuration
- Tenant-scoped feature flags

## Frontend

- Default tenant config model
- White-label shell component
- Trader app shell consumes branding defaults
- Admin shell references tenant management foundation

## Tests

- Tenant creation
- Duplicate slug/domain rejection
- Public config lookup by domain
- Branding update
- Theme update
- Feature flag update

## Acceptance Criteria

- A tenant can be created.
- Each tenant gets default branding, theme, and feature flags.
- Public tenant configuration can be resolved by domain.
- Branding can be changed without code changes.
- Theme can be changed without code changes.
- Feature flags are tenant scoped.

## Definition of Done

- Backend endpoints implemented.
- Database reference migration added.
- Frontend shell can represent tenant branding.
- Tests pass.
- No broker, trading, market data, scanner, or strategy logic introduced.

