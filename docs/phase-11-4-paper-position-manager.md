# Phase 11.4: Paper Trading Position Manager

## Objective

Create a standalone paper trading position manager that tracks open paper positions, current price, unrealized PnL, stop loss, targets, exit reason, and closed position state.

## Folder Structure

```text
apps/api/app/domain/paper/
tests/
docs/
```

## Files

- `apps/api/app/domain/paper/positions.py`
- `apps/api/app/domain/paper/__init__.py`
- `tests/test_paper_position_manager.py`

## Database

No database changes in Phase 11.4.

Paper position persistence will be added in a later persistence/API phase.

## APIs

No HTTP APIs in Phase 11.4.

Paper trading APIs will be added after wallet, order, and persistence phases are approved.

## Backend

- Open BUY intraday paper positions.
- Track current price.
- Calculate unrealized PnL.
- Detect stop loss, target 1, and target 2 conditions.
- Close positions with realized PnL and exit reason.
- Reject invalid quantities, prices, targets, and closed-position updates.

## Frontend

No frontend work in Phase 11.4.

## Tests

- Open position defaults.
- Mark-to-market PnL.
- Stop loss detection.
- Target detection.
- Close position realized PnL.
- Invalid position inputs.
- Closed position cannot be updated.

## Acceptance Criteria

- Paper positions are intraday only.
- Position manager is independent of broker adapters.
- Position manager is independent of real trading.
- PnL calculation is deterministic.
- SL and target detection are deterministic.
- Closed positions cannot be mutated.

## Definition of Done

- Paper position manager implemented.
- Tests pass.
- No API, database, broker, live trading, or execution wiring introduced.

