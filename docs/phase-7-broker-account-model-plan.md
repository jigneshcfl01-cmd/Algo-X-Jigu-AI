# Phase 7: Broker Account Model Plan

## Objective

Define the broker account model for future encrypted credential persistence.

## Files to Create or Update

- `apps/api/alembic/versions/0003_broker_account_model.sql`
- `docs/database/phase-7-broker-account-model.md`
- `docs/phase-7-broker-account-model-plan.md`
- `tests/test_broker_account_model_plan.py`

## Folder Changes

No new folders.

## Database Migrations

Reference schema only:

- `broker_accounts`
- `broker_tokens`
- `broker_logs`

Executable Alembic migration generation is deferred to the database foundation milestone.

## APIs

No APIs in Phase 7.

## Backend Implementation

No runtime backend implementation in Phase 7.

The phase defines the storage model that future broker account services must follow.

## Frontend Implementation

No frontend implementation in Phase 7.

Future broker settings screens will use this model after APIs are approved.

## Tests

Schema review tests verify:

- Required broker tables are documented.
- Encrypted token columns are present.
- Plaintext secret columns are not present.
- Tenant and user ownership are present.

## Commands to Run

```powershell
python -m pytest tests
ruff check .
```

## Verification Steps

1. Review `0003_broker_account_model.sql`.
2. Confirm every broker account has `tenant_id` and `user_id`.
3. Confirm token columns are encrypted-prefixed.
4. Confirm no plaintext token field exists.
5. Run test suite.

## Definition of Done

- Broker account schema reference exists.
- Broker token security model is documented.
- Schema review tests pass.
- No runtime credential storage is implemented.
- No live broker integration is implemented.

