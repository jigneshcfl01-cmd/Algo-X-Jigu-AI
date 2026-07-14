# Market Data SDK Contracts

Phase 3 establishes the market data provider boundary.

## Provider Interface

Every market data provider must support:

- `connect`
- `disconnect`
- `get_historical`
- `subscribe`
- `unsubscribe`
- `get_ltp`
- `get_candle`
- `health`

## Default Provider

- `angel_one`

## Rules

- Scanner and strategy modules must never call Angel One directly.
- Providers are selected through configuration.
- Provider-specific behavior belongs inside adapters.
- Live credentials and real API calls are not implemented in Phase 3.

