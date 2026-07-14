# Phase 1: Authentication

## Objective

Build the authentication foundation for AlgoX AI with JWT access tokens, refresh tokens, registration, login, logout, role assignment, tenant-aware user records, and frontend auth screens.

## Folder Structure

```text
apps/api/app/core/
apps/api/app/domain/auth/
apps/api/app/interfaces/http/
apps/api/app/infrastructure/
apps/web/app/login/
apps/web/app/register/
apps/web/app/forgot-password/
apps/admin/app/login/
```

## Files

- `apps/api/app/core/config.py`
- `apps/api/app/core/security.py`
- `apps/api/app/domain/auth/models.py`
- `apps/api/app/domain/auth/repository.py`
- `apps/api/app/domain/auth/schemas.py`
- `apps/api/app/domain/auth/service.py`
- `apps/api/app/interfaces/http/auth_router.py`
- `apps/api/app/interfaces/http/response.py`
- `apps/api/alembic/versions/0001_auth_foundation.sql`
- `tests/test_auth_api.py`

## Database

Phase 1 defines:

- `users`
- `roles`
- `sessions`
- `refresh_tokens`

## APIs

- `POST /api/v1/auth/register`
- `POST /api/v1/auth/login`
- `POST /api/v1/auth/refresh`
- `POST /api/v1/auth/logout`
- `GET /api/v1/auth/profile`

## Backend

- Repository layer
- Service layer
- Argon2id password hashing
- JWT access and refresh tokens
- Tenant-aware profile access check
- Standard response envelope

## Frontend

- Trader login screen
- Trader register screen
- Forgot password placeholder screen
- Admin login screen

## Tests

- Register
- Duplicate email rejection
- Login
- Profile access
- Tenant isolation check
- Refresh token
- Logout

## Acceptance Criteria

- Users can register.
- Users can log in and receive JWT access and refresh tokens.
- Profile requires a bearer token.
- Tenant mismatch is denied.
- Duplicate registration is rejected.
- Refresh token creates a new token pair.
- Logout revokes the supplied refresh token.

## Definition of Done

- Backend endpoints implemented.
- Database model boundary implemented.
- Frontend auth screens created.
- Tests pass.
- No broker, trading, market data, or strategy logic introduced.

