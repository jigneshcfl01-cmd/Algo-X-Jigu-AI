# Broker SDK Contracts

Phase 4.1 establishes provider-independent broker contracts only.

## Broker Interface

Every broker adapter must support:

- `login`
- `buy`
- `sell`
- `modify`
- `cancel`
- `positions`
- `orders`
- `funds`
- `health`

## Default Broker

- `dhan`

## Default Trading Constraints

- Intraday only
- Market orders only
- Buy and sell methods are available at the adapter level, but strategy-generated release-one entries are BUY-only.
- Leverage and capital allocation are not broker constants. They come from risk/configuration services.

## Rules

- Strategies must never call broker adapters directly.
- Execution services must depend on the `Broker` interface, not concrete providers.
- Broker adapters must never log credentials.
- All mutation calls must carry `correlation_id` and `idempotency_key`.
- Live Dhan integration is not implemented in Phase 4.1.

