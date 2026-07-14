# Phase 4.3: Broker Provider APIs

## Objective

Expose safe broker provider APIs for provider discovery, health, connect, and disconnect using the Dhan adapter shell.

## Folder Structure

```text
apps/api/app/domain/broker/
apps/api/app/interfaces/http/
tests/
docs/
```

## Files

- `apps/api/app/domain/broker/schemas.py`
- `apps/api/app/domain/broker/service.py`
- `apps/api/app/interfaces/http/broker_router.py`
- `tests/test_broker_api.py`

## Database

No database changes in Phase 4.3.

Broker account persistence and encrypted token storage begin later.

## APIs

- `GET /api/v1/brokers/providers`
- `GET /api/v1/brokers/health`
- `POST /api/v1/brokers/connect`
- `POST /api/v1/brokers/disconnect`

## Backend

- Broker service layer.
- Broker provider list.
- Broker health endpoint.
- Safe connect shell using client ID only.
- Safe disconnect shell.
- Unknown broker rejection.

## Frontend

No frontend work in Phase 4.3.

Future broker settings UI will consume these APIs.

## Tests

- Provider list includes Dhan.
- Health returns Dhan shell readiness.
- Connect returns shell connection result.
- Disconnect returns shell disconnected result.
- Unknown broker is rejected.

## Acceptance Criteria

- Broker APIs expose provider status without live orders.
- Dhan is the default broker provider.
- No real broker credentials are accepted or stored.
- No live order APIs are exposed.
- Unknown providers return a standard error envelope.

## Definition of Done

- Broker service implemented.
- Broker router implemented.
- Dhan shell supports safe disconnect.
- Tests pass.
- No live broker integration introduced.

