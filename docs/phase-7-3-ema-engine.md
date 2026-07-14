# Phase 7.3: EMA Engine

## Objective

Implement a deterministic EMA calculation engine for normalized candle data.

## Folder Structure

```text
apps/api/app/domain/indicators/
packages/indicator-sdk/
tests/
docs/
```

## Files

- `apps/api/app/domain/indicators/ema.py`
- `apps/api/app/domain/indicators/__init__.py`
- `packages/indicator-sdk/ema.md`
- `tests/test_ema_engine.py`

## Database

No database changes in Phase 7.3.

Indicator persistence begins in a later indicator persistence phase.

## APIs

No HTTP APIs in Phase 7.3.

Indicator APIs begin after calculation and persistence are approved.

## Backend

- Implement EMA calculation.
- Seed first EMA value using SMA of the first period.
- Return `None` for values before enough candles exist.
- Add latest EMA helper.
- Add rising EMA helper.
- Validate empty input, invalid periods, and insufficient candles.

## Frontend

No frontend work in Phase 7.3.

## Tests

- EMA values match known reference output.
- Latest EMA returns final calculated value.
- EMA rising returns true for rising EMA values.
- Invalid period is rejected.
- Insufficient candles are rejected.

## Acceptance Criteria

- EMA engine is deterministic.
- EMA works for EMA 9, EMA 15, and any positive integer period.
- EMA consumes normalized candles only.
- EMA has no dependency on broker, market data provider, scanner, strategy, risk, or execution.
- Tests pass with documented reference values.

## Definition of Done

- EMA implementation complete.
- Indicator SDK docs updated.
- Tests pass.
- No scanner, strategy, or trading integration introduced.

