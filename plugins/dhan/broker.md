# Dhan Broker Plugin

Phase 4.2 creates the Dhan broker adapter shell only.

## Status

- Provider name: `dhan`
- Default order provider: yes
- Live order calls: not implemented in Phase 4.2
- Health check: adapter-level shell
- Login: local session shell only

## Rules

- The adapter implements the `Broker` contract.
- It must not place live orders in Phase 4.2.
- It must not log credentials.
- Future live methods must preserve idempotency and correlation IDs.

## Future Work

- Secure credential loading
- Dhan session validation
- Funds API
- Orders API
- Positions API
- Market order placement
- Modify/cancel order support
- Broker circuit breaker

