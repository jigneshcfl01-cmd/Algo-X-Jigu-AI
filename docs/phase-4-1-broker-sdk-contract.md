# Phase 4.1: Broker SDK Contract Foundation

## Objective

Create the provider-independent broker SDK contract so future execution services can depend on a stable interface instead of Dhan, Angel, Zerodha, or any concrete broker.

## Folder Structure

```text
apps/api/app/domain/broker/
packages/broker-sdk/
tests/
```

## Files

- `apps/api/app/domain/broker/contracts.py`
- `packages/broker-sdk/contracts.md`
- `tests/test_broker_contract.py`

## Database

No database changes in Phase 4.1.

Broker account persistence begins in a later phase.

## APIs

No HTTP APIs in Phase 4.1.

Broker provider APIs begin in Phase 6.

## Backend

- Define normalized broker credentials, session, health, funds, order, position, and response models.
- Define broker interface with login, buy, sell, modify, cancel, positions, orders, funds, and health.
- Require idempotency and correlation identifiers on order requests.

## Frontend

No frontend work in Phase 4.1.

## Tests

- Contract can be implemented by a fake broker.
- Buy order request supports market/intraday constraints.
- Health, funds, orders, and positions return normalized data.

## Acceptance Criteria

- Trading engine can depend on broker interface only.
- No concrete broker integration is implemented.
- No live order placement exists.
- Order mutations include idempotency and correlation fields.
- Broker contract supports Dhan, Angel, Zerodha, Upstox, Shoonya, and future providers.

## Definition of Done

- Broker contracts implemented.
- Broker SDK documentation updated.
- Contract tests pass.
- No trading, execution, or live broker code introduced.

