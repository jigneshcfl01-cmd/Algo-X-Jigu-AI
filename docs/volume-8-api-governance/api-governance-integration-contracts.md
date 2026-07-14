# Volume 8: API Governance and Integration Contracts

Version: 1.0

## Section 1: API Governance

### 1.1 API Principles

Every API must satisfy these rules:

- API-first development
- OpenAPI 3.1 specification
- Backward compatible
- Version controlled
- Stateless
- JWT protected
- Role-based authorization, RBAC
- Tenant aware
- Rate limited
- Idempotent where applicable
- Fully auditable
- Observable
- Testable

No frontend screen should consume undocumented APIs.

## Section 2: API Classification

The platform APIs are divided into domains.

### Authentication APIs

Base path:

- `/api/v1/auth/*`

Examples:

- Login
- Logout
- Refresh token
- Register
- Forgot password
- Change password
- MFA
- Session management

### User APIs

Base path:

- `/api/v1/users/*`

Examples:

- Profile
- Preferences
- Theme
- Language
- Timezone

### Other API Domains

- Watchlist APIs: `/api/v1/watchlists/*`
- Market data APIs: `/api/v1/market/*`
- Scanner APIs: `/api/v1/scanner/*`
- Strategy APIs: `/api/v1/strategies/*`
- Paper trading APIs: `/api/v1/paper/*`
- Live trading APIs: `/api/v1/live/*`
- Order APIs: `/api/v1/orders/*`
- Position APIs: `/api/v1/positions/*`
- Trade APIs: `/api/v1/trades/*`
- AI APIs: `/api/v1/ai/*`
- Analytics APIs: `/api/v1/analytics/*`
- Reports APIs: `/api/v1/reports/*`
- White label APIs: `/api/v1/tenant/*`
- Admin APIs: `/api/v1/admin/*`

## Section 3: Request Standards

Every request must include:

```http
Authorization: Bearer <JWT>
Content-Type: application/json
Accept: application/json
X-Request-ID: <request-id>
X-Correlation-ID: <correlation-id>
Idempotency-Key: <idempotency-key>
```

`Idempotency-Key` is mandatory for mutation endpoints and optional for read-only endpoints.

## Section 4: Standard Response Format

Every API must return the same structure.

```json
{
  "success": true,
  "code": "SUCCESS",
  "message": "Order created successfully",
  "data": {},
  "errors": [],
  "meta": {
    "request_id": "",
    "correlation_id": "",
    "timestamp": "",
    "api_version": "v1"
  }
}
```

No custom response formats are allowed.

## Section 5: Error Contract

Errors must be standardized.

Example:

```json
{
  "success": false,
  "code": "BROKER_OFFLINE",
  "message": "Broker is currently unavailable.",
  "errors": [
    {
      "field": "broker",
      "reason": "Connection Lost"
    }
  ]
}
```

Error codes must be stable, documented, and safe for frontend handling.

## Section 6: API Lifecycle

Every API follows the same lifecycle.

```text
Request
    |
    v
Validation
    |
    v
Authentication
    |
    v
Authorization
    |
    v
Business Rules
    |
    v
Database
    |
    v
Audit Log
    |
    v
Response
    |
    v
Metrics
    |
    v
Tracing
```

## Section 7: Complete Order Execution Sequence

```text
Market Opens
    |
    v
Angel One WebSocket Connected
    |
    v
Receive Tick
    |
    v
Build 5 Minute Candle
    |
    v
Update Indicator Engine
    |
    v
EMA 9
    |
    v
EMA 15
    |
    v
Scanner Engine
    |
    v
Run Strategy 1
    |
    v
Run Strategy 2
    |
    v
Quality Filter
    |
    v
Risk Engine
    |
    v
Capital Engine
    |
    v
Generate BUY Signal
    |
    v
Trading Mode?
    |
    +---- Paper ----> Paper Order Engine
    |                    |
    |                    v
    |              Virtual Position
    |                    |
    |                    v
    |              PnL Engine
    |                    |
    |                    v
    |              Analytics
    |
    Live
    |
    v
Dhan Broker SDK
    |
    v
Market BUY Order
    |
    v
Broker ACK
    |
    v
Position Engine
    |
    v
SL Engine
    |
    v
Target Engine
    |
    v
Trailing Engine
    |
    v
Trade Close
    |
    v
Trade Journal
    |
    v
Analytics
    |
    v
Reports
```

## Section 8: Complete Signal Lifecycle

```text
Scanner
    |
    v
Signal Generated
    |
    v
Strategy Validation
    |
    v
Quality Validation
    |
    v
Risk Validation
    |
    v
Confidence Score
    |
    v
Duplicate Detection
    |
    v
Paper / Live Routing
    |
    v
Execution
    |
    v
Monitoring
    |
    v
Close
    |
    v
Archive
```

## Section 9: Paper Trading Sequence

```text
BUY Signal
    |
    v
Virtual Wallet Check
    |
    v
Margin Calculation
    |
    v
Virtual Order
    |
    v
Virtual Position
    |
    v
Tick Updates
    |
    v
PnL Calculation
    |
    v
Target Hit
    |
    v
Wallet Update
    |
    v
Analytics
    |
    v
Trade Journal
```

## Section 10: Live Trading Sequence

```text
BUY Signal
    |
    v
Risk Engine
    |
    v
Capital Engine
    |
    v
5x Leverage
    |
    v
Quantity Engine
    |
    v
Dhan Market Order
    |
    v
Broker ACK
    |
    v
Exchange ACK
    |
    v
Filled
    |
    v
Position Monitoring
    |
    v
Exit Engine
    |
    v
Trade Closed
    |
    v
Reports
```

## Section 11: Broker Abstraction

Strategies must never know the broker.

```text
Strategy
    |
    v
Execution Service
    |
    v
Broker Adapter
    |
    +---- Angel
    +---- Dhan
    +---- Zerodha
    +---- Upstox
    +---- Shoonya
    +---- Future Brokers
```

Changing broker must require configuration only, except when adding a new adapter plugin.

## Section 12: Market Data Abstraction

```text
Scanner
    |
    v
Market SDK
    |
    +---- Angel
    +---- Dhan
    +---- Upstox
    +---- TradingView
    +---- Polygon
    +---- Any Provider
```

Scanner and strategy logic must consume normalized market data, not provider-specific payloads.

## Section 13: Event Contract

Every internal event must use a standard format.

```json
{
  "event_id": "",
  "event_type": "",
  "module": "",
  "symbol": "",
  "payload": {},
  "timestamp": ""
}
```

Example event types:

- `SIGNAL_GENERATED`
- `ORDER_PLACED`
- `POSITION_OPENED`
- `POSITION_CLOSED`
- `TARGET_HIT`
- `SL_HIT`

## Section 14: WebSocket Contract

Channels:

- `market.tick`
- `market.candle`
- `scanner.progress`
- `scanner.completed`
- `signal.generated`
- `signal.cancelled`
- `order.updated`
- `position.updated`
- `trade.closed`
- `analytics.updated`
- `notification.created`
- `system.health`

All WebSocket messages must be versioned.

## Section 15: Identity and Traceability

Every trade must be traceable using:

- `request_id`
- `correlation_id`
- `signal_id`
- `order_id`
- `broker_order_id`
- `exchange_order_id`
- `position_id`
- `trade_id`

This enables complete end-to-end debugging.

## Section 16: Retry and Failure Policy

Retry and failure rules:

- Market data reconnect: automatic with exponential backoff
- Broker retry: configurable and must never create duplicate orders
- Scanner retry: resume from last processed symbol
- Notification retry: queue-based
- Background jobs: dead letter queue after repeated failures

## Section 17: API Security

Security requirements:

- JWT authentication
- RBAC
- Tenant isolation
- API rate limiting
- Encrypted broker tokens
- Secret rotation
- Request validation
- Response validation
- Audit trail
- Optional IP allowlist
- Future MFA

## Section 18: Observability

Every API must emit:

- Structured logs
- Metrics
- Trace ID
- Latency
- Error count
- Success count
- Queue time

This enables monitoring dashboards and production debugging.

## Section 19: Definition of Done

An API is complete only when:

- OpenAPI documentation exists.
- Unit tests pass.
- Integration tests pass.
- Authorization is verified.
- Audit logging is implemented.
- Metrics are emitted.
- Error handling is standardized.
- Idempotency is verified where applicable.
- Backward compatibility is maintained.

## Section 20: Coding Rules for Codex

Codex must never:

- Access broker APIs directly from strategies.
- Access the database directly from the UI.
- Hardcode broker names.
- Hardcode market provider names.
- Hardcode leverage values.
- Hardcode watchlists.
- Duplicate business logic.

Codex must always:

- Use the service layer.
- Use the repository layer.
- Use dependency injection.
- Use adapters.
- Use event-driven communication.
- Use configuration-first design.

## Section 21: Enterprise Improvements

### 1. Contract Testing

Use contract testing, such as Pact, so frontend and backend API compatibility can be automatically verified.

### 2. AsyncAPI Specification

Document WebSocket and event-driven contracts with AsyncAPI, similar to how REST APIs are documented with OpenAPI.

### 3. Consumer-Driven Contracts

Allow the mobile app, web app, and admin panel to define their required API contracts.

### 4. API Compatibility Matrix

Document which frontend, mobile, admin, and API versions are compatible with each API release.

### 5. Deprecation and Migration Guide

When replacing an endpoint, define the migration timeline, compatibility rules, deprecation date, and removal date.

## Section 22: Deliverables

After this volume, the project has:

- Enterprise API standards
- Integration architecture
- Request and response contracts
- Sequence architecture
- Event contracts
- WebSocket contracts
- Security standards
- Observability standards
- Codex coding rules

This document acts as the shared implementation contract for frontend, backend, integration, and automation teams.

