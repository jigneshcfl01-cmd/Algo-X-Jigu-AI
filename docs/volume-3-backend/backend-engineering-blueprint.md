# Volume 3: Backend Engineering Blueprint

Version: 1.0

## Chapter 1: Backend Philosophy

The backend must be provider-independent, strategy-independent, plugin-based, configurable, and enterprise-ready.

Core backend principles:

- The backend must never depend directly on any broker.
- The backend must never depend directly on any market data provider.
- The backend must never depend directly on any strategy.
- Everything must be plugin-based.
- Everything must be replaceable.
- Everything must be versioned.
- Everything must be configurable.
- Everything must be white-label ready.
- Everything must support enterprise scale.

## Chapter 2: Backend Stack

| Area | Technology |
| --- | --- |
| Framework | FastAPI |
| Language | Python |
| Database | PostgreSQL |
| Managed Database | Supabase |
| Cache / Event Bus | Redis |
| Managed Redis | Upstash |
| ORM | SQLAlchemy |
| Migration | Alembic |
| Authentication | JWT, refresh token, OAuth-ready |
| Documentation | Swagger, OpenAPI |
| Queue | Redis Queue |
| Scheduler | APScheduler |
| Realtime | WebSocket |
| Container | Docker |
| Initial Deployment | Railway |
| Future Deployment | AWS, Azure, GCP, Kubernetes |

## Chapter 3: Microservice Structure

```text
Frontend
    |
    v
API Gateway
    |
    v
Authentication Service
    |
    v
Trading Service
    |
    v
Market Data Service
    |
    v
Scanner Service
    |
    v
Strategy Service
    |
    v
Indicator Service
    |
    v
Risk Engine
    |
    v
Execution Engine
    |
    v
Notification Service
    |
    v
Analytics Service
    |
    v
AI Service
    |
    v
Database
```

This structure describes logical service boundaries. The first implementation may run as a modular monolith, but boundaries must remain clear so services can be separated later.

## Chapter 4: Services

### Authentication Service

Responsibilities:

- Login
- Register
- JWT
- Permissions
- Roles
- Sessions

### User Service

Responsibilities:

- Profile
- Settings
- Broker accounts
- Watchlists
- Theme
- Telegram configuration

### Market Data Service

Responsibilities:

- Connect
- Reconnect
- Subscribe
- Unsubscribe
- Historical data
- Realtime candle data
- Realtime tick data

### Scanner Service

Responsibilities:

- Load watchlist
- Scan
- Schedule
- Ranking
- Filter

### Indicator Service

Responsibilities:

- EMA
- VWAP
- ATR
- MACD
- RSI
- ADX
- Supertrend
- CPR
- Volume

### Strategy Service

Responsibilities:

- Load strategy
- Run strategy
- Validate rules
- Generate signal
- Version strategy

### Risk Service

Responsibilities:

- Capital validation
- Exposure validation
- Duplicate trade prevention
- 5x leverage validation
- Position size validation
- Stop trading rules

### Execution Service

Responsibilities:

- Buy
- Sell
- Modify
- Cancel
- Retry
- Square off

### Notification Service

Responsibilities:

- Telegram
- WhatsApp
- Email
- Push

### AI Service

Responsibilities:

- Confidence score
- Journal
- Trade review
- Market summary

## Chapter 5: Database Structure

### User Module

- `users`
- `roles`
- `permissions`
- `sessions`
- `refresh_tokens`

### Broker Module

- `broker_accounts`
- `broker_tokens`
- `broker_logs`
- `broker_status`

### Market Data Module

- `market_provider`
- `market_connections`
- `market_cache`
- `market_ticks`
- `market_candles`
- `market_status`

### Scanner Module

- `watchlists`
- `watchlist_symbols`
- `scanner_jobs`
- `scanner_logs`
- `scanner_results`
- `scanner_filters`

### Indicator Module

- `indicator_values`
- `indicator_cache`
- `indicator_logs`

### Strategy Module

- `strategies`
- `strategy_versions`
- `strategy_rules`
- `strategy_logs`
- `strategy_templates`

### Signal Module

- `signals`
- `signal_logs`
- `signal_history`
- `signal_filters`

### Order Module

- `orders`
- `order_logs`
- `order_events`

### Position Module

- `positions`
- `position_logs`

### Trade Module

- `trades`
- `trade_logs`
- `trade_reports`

### Paper Trading Module

- `paper_wallet`
- `paper_orders`
- `paper_positions`
- `paper_trades`
- `paper_reports`

### Real Trading Module

- `real_orders`
- `real_positions`
- `real_reports`

### Risk Module

- `risk_profiles`
- `risk_events`
- `risk_logs`

### Notification Module

- `notifications`
- `telegram_logs`
- `email_logs`
- `push_logs`

### Audit Module

- `audit_logs`
- `system_logs`
- `error_logs`
- `activity_logs`

### Settings Module

- `settings`
- `feature_flags`
- `white_label`
- `themes`
- `branding`

### AI Module

- `ai_journal`
- `ai_summary`
- `ai_reviews`
- `ai_recommendation`

## Chapter 6: Event-Driven System

No module should directly call another module for trading-critical workflows. The backend should use events to keep services decoupled and resilient.

Example:

```text
Scanner
    |
    v
Signal Generated
    |
    v
Event Bus
    |
    v
Strategy
    |
    v
Risk
    |
    v
Execution
    |
    v
Notification
    |
    v
Analytics
```

## Chapter 7: Event Types

Core event types:

- `market.connected`
- `market.disconnected`
- `scanner.started`
- `scanner.finished`
- `signal.generated`
- `signal.rejected`
- `risk.passed`
- `risk.failed`
- `order.placed`
- `order.rejected`
- `target.hit`
- `sl.hit`
- `trade.closed`
- `telegram.sent`
- `ai.completed`

## Chapter 8: Redis Channels

Recommended Redis channels:

- `market`
- `scanner`
- `signals`
- `orders`
- `notifications`
- `analytics`
- `ai`
- `audit`

## Chapter 9: Authentication Flow

```text
User
    |
    v
Login
    |
    v
JWT
    |
    v
Refresh Token
    |
    v
Role
    |
    v
Permissions
    |
    v
Dashboard
```

## Chapter 10: Market Data Flow

```text
Angel
    |
    v
Market Provider
    |
    v
WebSocket
    |
    v
Redis
    |
    v
Scanner
    |
    v
Indicators
    |
    v
Strategies
    |
    v
Signals
```

## Chapter 11: Scanner Flow

```text
Market Open
    |
    v
Load NIFTY500
    |
    v
Market Filter
    |
    v
Gap Filter
    |
    v
EMA Filter
    |
    v
Strategy Engine
    |
    v
Quality Filter
    |
    v
Risk
    |
    v
Signal
```

## Chapter 12: Strategy Pipeline

### Strategy 1: 1% Breakout

```text
Previous Close
    |
    v
Gap Up
    |
    v
EMA9 > EMA15
    |
    v
EMA Rising
    |
    v
First Candle
    |
    v
Second Candle
    |
    v
Breakout
    |
    v
Quality
    |
    v
Risk
    |
    v
BUY Signal
```

### Strategy 2: EMA Pullback

```text
EMA9 > EMA15
    |
    v
Gap Up
    |
    v
EMA Rising
    |
    v
Pullback
    |
    v
Breakout
    |
    v
Quality
    |
    v
Risk
    |
    v
BUY Signal
```

## Chapter 13: Order Flow

```text
Signal
    |
    v
Paper?
    |
    +---- YES ----> Paper Order
    |                    |
    |                    v
    |              Paper Position
    |                    |
    |                    v
    |              Paper Exit
    |
    NO
    |
    v
Risk
    |
    v
Capital Allocation
    |
    v
5x
    |
    v
Market BUY
    |
    v
SL
    |
    v
Target
    |
    v
Trailing
    |
    v
Exit
```

## Chapter 14: Capital Engine

Default capital allocation:

```text
Capital
    |
    +---- 50% ----> Trade 1 ----> 5x ----> Market
    |
    +---- 50% ----> Trade 2 ----> 5x ----> Market
```

Future behavior:

- Configurable allocation percentage
- Configurable leverage
- Configurable maximum open trades
- Configurable order type
- Configurable tenant-level defaults
- Configurable user-level overrides where permitted

## Chapter 15: Plugin System

Everything should be plugin-enabled where practical.

Plugin categories:

- Broker
- Indicator
- Scanner
- Strategy
- Notification
- Market data
- AI
- Analytics

Plugin contracts must be explicit, versioned, and tested. Core business logic must depend on interfaces, not plugin implementations.

## Chapter 16: Enterprise Improvements

These backend improvements are important for long-term product quality, reliability, and compliance.

### 1. Idempotency Engine

Every signal and order must use a unique idempotency key so retries, duplicate events, network issues, or worker restarts do not place the same order twice.

Required behavior:

- Generate idempotency keys for signals, orders, and broker calls.
- Store processed keys with status.
- Reject or safely return the existing result for duplicate keys.
- Include the idempotency key in audit logs and order logs.

### 2. Dead Letter Queue

If a background job repeatedly fails, it must be moved to a dead letter queue and administrators must be alerted.

Applicable jobs:

- Scanner jobs
- Notification jobs
- Broker calls
- Market data sync
- AI jobs
- Analytics jobs

The goal is to prevent one failing workload from stopping the entire system.

### 3. Distributed Locking

Scanner and scheduler workloads must use Redis-based distributed locks so the same scan is not accidentally executed by multiple workers.

Required lock use cases:

- Market open scanner startup
- NIFTY 500 scan cycle
- Auto square-off
- Daily report generation
- Broker reconciliation

### 4. Broker Circuit Breaker

If a broker API repeatedly fails or times out, the execution service must activate a temporary circuit breaker.

Circuit breaker behavior:

- Stop new live orders for the affected broker account or broker provider.
- Continue paper trading where safe.
- Alert administrators and affected users.
- Retry health checks on a controlled schedule.
- Resume live order placement only after recovery criteria are met.

### 5. Immutable Trade Ledger

The platform must maintain an immutable trade ledger for orders, executions, fills, exits, adjustments, and reconciliation events.

Reports and analytics should be derived from this ledger wherever possible.

Benefits:

- Stronger auditing
- Better reconciliation
- Easier debugging
- Future compliance readiness
- Reliable historical reporting

