# Phase 4.2: Dhan Broker Adapter Shell

## Objective

Create the Dhan broker adapter shell and broker registry while preventing any live broker order placement.

## Folder Structure

```text
apps/api/app/infrastructure/broker/
plugins/dhan/
tests/
```

## Files

- `apps/api/app/infrastructure/broker/dhan_adapter.py`
- `apps/api/app/infrastructure/broker/registry.py`
- `plugins/dhan/broker.md`
- `tests/test_dhan_broker_adapter.py`

## Database

No database changes in Phase 4.2.

Broker account persistence and encrypted token storage begin later.

## APIs

No HTTP APIs in Phase 4.2.

Broker provider APIs begin in Phase 4.3.

## Backend

- Add Dhan adapter shell.
- Add broker registry.
- Read default broker from `ORDER_PROVIDER`.
- Return safe rejected order responses for live mutation methods.
- Return empty normalized positions/orders/funds in shell mode.

## Frontend

No frontend work in Phase 4.2.

## Tests

- Dhan is the default broker when `ORDER_PROVIDER=dhan`.
- Dhan adapter implements the broker contract.
- Login creates an adapter-local session shell.
- Buy/sell/modify/cancel do not place live orders and return rejected shell responses.
- Positions/orders/funds return normalized empty shell data.

## Acceptance Criteria

- Dhan broker adapter shell exists.
- Broker registry resolves the default provider from configuration.
- No live Dhan API call exists.
- No live order placement exists.
- Trading engine can later depend on `Broker`, not Dhan.

## Definition of Done

- Adapter shell implemented.
- Registry implemented.
- Dhan plugin docs updated.
- Tests pass.
- No execution service or broker API routes introduced.

