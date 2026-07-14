# Phase 3: Market Data SDK

## Objective

Create the market data SDK foundation with Angel One as the default provider boundary while keeping provider selection configurable and isolated from scanner, strategy, and trading logic.

## Folder Structure

```text
apps/api/app/domain/market_data/
apps/api/app/infrastructure/market_data/
apps/api/app/interfaces/http/
packages/market-data-sdk/
plugins/angel/
tests/
```

## Files

- `apps/api/app/domain/market_data/contracts.py`
- `apps/api/app/domain/market_data/schemas.py`
- `apps/api/app/domain/market_data/service.py`
- `apps/api/app/infrastructure/market_data/angel_provider.py`
- `apps/api/app/infrastructure/market_data/registry.py`
- `apps/api/app/interfaces/http/market_data_router.py`
- `packages/market-data-sdk/contracts.md`
- `plugins/angel/market-data.md`
- `tests/test_market_data_api.py`

## Database

No database tables are added in Phase 3.

Market provider account persistence begins in a later provider-account/security phase.

## APIs

- `GET /api/v1/market/providers`
- `GET /api/v1/market/health`
- `POST /api/v1/market/connect`
- `POST /api/v1/market/disconnect`

## Backend

- Market provider abstract contract
- Angel One adapter shell
- Provider registry
- Config-driven default provider selection
- Market data service layer
- Standard API envelope

## Frontend

No dedicated market data screen in Phase 3.

Future frontend work will consume these APIs for market data status and reconnect controls.

## Tests

- Provider list includes Angel One
- Default provider health works
- Connect/disconnect lifecycle returns expected status
- Unknown provider is rejected

## Acceptance Criteria

- Angel One is the default market data provider.
- Provider selection is configuration-driven.
- Market data provider interface exists.
- Angel One adapter shell implements the interface.
- HTTP endpoints expose provider list, health, connect, and disconnect.
- Scanner and strategy modules do not directly call provider APIs.

## Definition of Done

- Backend contracts implemented.
- Provider registry implemented.
- Angel adapter shell implemented.
- Tests pass.
- No real market data credentials or live API calls are introduced.

