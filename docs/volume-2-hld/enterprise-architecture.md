# Volume 2: High Level Design

Version: 1.0

## Chapter 1: Enterprise Architecture

The platform follows a modular, event-driven enterprise architecture. Frontend, API, trading, broker, market data, risk, and AI responsibilities are separated so the system can scale independently and remain white-label configurable.

```text
                        INTERNET
                            |
                    Cloudflare (Future)
                            |
                            v
                    Vercel (Frontend)
                            |
                     HTTPS / REST
                            |
                            v
                     API Gateway
                            |
       +--------------------+--------------------+
       |                    |                    |
       v                    v                    v
 Authentication       Trading Engine       Admin API
       |                    |                    |
       +--------------+-----+-------------+------+
                      |                   |
                      v                   v
              Event Bus (Redis)     Background Workers
                      |                   |
        +-------------+--------------+----+--------------+
        v             v              v                   v
 Market Data     Scanner Engine  Strategy Engine   Risk Engine
        |             |              |                   |
        +-------------+------+-------+--------------+
                             v                      v
                    Order Execution Engine     AI Engine
                             |                      |
                             v                      v
                     Broker Adapter          Analytics Engine
                             |
       +-----------+----------+-----------+-----------+
       v           v          v           v
     Dhan       Angel     Zerodha     Upstox
```

### Architecture Summary

- Users access the platform through the frontend hosted on Vercel.
- Requests flow through an API Gateway before reaching domain modules.
- Authentication, trading APIs, and admin APIs are separated.
- Redis is used as the event bus for scanner, strategy, execution, and worker coordination.
- Background workers handle long-running and scheduled workloads.
- Market data, broker execution, risk, strategy, and AI modules communicate through defined interfaces.
- Broker and market data providers are adapter-based and replaceable.

## Chapter 2: Project Structure

The repository should use a monorepo layout that separates applications, shared packages, plugins, strategies, watchlists, documentation, tests, and deployment assets.

```text
AlgoX/

apps/
    web/
    api/
    admin/
    worker/
    scheduler/

packages/
    broker-sdk/
    market-data-sdk/
    strategy-sdk/
    scanner-sdk/
    risk-sdk/
    indicator-sdk/
    ai-sdk/
    notification-sdk/
    common/

plugins/
    angel/
    dhan/
    zerodha/
    upstox/
    fyers/

strategies/
    breakout1/
    emapullback/
    orb/
    vwap/

watchlists/
    nifty500.csv
    fno.csv
    sectors.csv

docs/

tests/

docker/
```

### Structure Rules

- `apps/web` contains the trader dashboard and tenant-facing web app.
- `apps/admin` contains platform, tenant, and white label administration.
- `apps/api` contains REST APIs and gateway-facing application services.
- `apps/worker` contains async event processors and background workers.
- `apps/scheduler` contains scheduled market jobs, scanner jobs, and calendar-aware tasks.
- `packages/*` contains reusable domain SDKs and shared logic.
- `plugins/*` contains provider-specific integrations.
- `strategies/*` contains system and custom strategy packages.
- `watchlists/*` contains default and imported watchlist sources.

## Chapter 3: Architecture Rules

### Rule 1: Strategies Must Not Directly Call Brokers

Wrong:

```text
Strategy
   |
   v
Broker
```

Correct:

```text
Strategy
   |
   v
Signal
   |
   v
Execution Engine
   |
   v
Broker
```

Strategies are responsible for generating signals. Execution decisions, broker routing, order placement, and trade lifecycle management belong to the execution engine.

### Rule 2: Strategies Must Not Read Provider APIs Directly

Wrong:

```text
Strategy
   |
   v
Angel API
```

Correct:

```text
Market Data
   |
   v
Scanner
   |
   v
Strategy
```

Strategies receive normalized market context from the scanner and indicator engine. They must not depend on Angel, Dhan, Zerodha, Upstox, or any other provider API.

### Rule 3: Brokers Must Be Replaceable

Current example:

```text
Angel Market Data
   |
   v
Dhan Execution
```

Future example:

```text
Upstox Market Data
   |
   v
Upstox Execution
```

Broker replacement must be configuration-driven. Provider-specific differences belong inside adapters, not core business logic.

## Chapter 4: Core Modules

### Authentication

Responsibilities:

- Login
- Registration
- JWT handling
- Roles
- Permissions

### Market Data

Responsibilities:

- Live data
- Historical data
- WebSocket connections
- Tick data
- Candle data

### Scanner

Responsibilities:

- NIFTY 500 scan
- Watchlist scan
- Market filter
- Gap filter
- EMA filter

### Indicator Engine

Responsibilities:

- EMA
- VWAP
- RSI
- MACD
- ATR
- Supertrend
- CPR
- ADX
- Volume indicators

### Strategy Engine

Responsibilities:

- Run 1% Breakout
- Run EMA Pullback
- Run future system strategies
- Run custom no-code strategies
- Generate normalized strategy signals

### Risk Engine

Responsibilities:

- Capital allocation
- 5x default leverage validation
- Position size validation
- Exposure validation
- Duplicate order prevention
- Daily loss checks
- Daily profit checks

### Execution Engine

Responsibilities:

- Buy
- Sell
- Modify
- Cancel
- Trailing stop
- Partial exit
- Paper execution routing
- Real broker execution routing

### AI Engine

Responsibilities:

- Confidence score
- Trade rating
- Journal generation
- Trade summary
- Future market regime detection
- Future news filter integration

### Dashboard

Responsibilities:

- PnL
- Reports
- Analytics
- Signals
- Trades
- Orders
- Logs

### Notification

Responsibilities:

- Telegram
- WhatsApp
- Email
- Push notifications

## Chapter 5: Market Data Adapter

All market data providers must implement a common provider interface.

```ts
interface MarketProvider {
  connect(): Promise<void>;
  disconnect(): Promise<void>;
  getHistorical(request: HistoricalDataRequest): Promise<Candle[]>;
  subscribe(request: SubscriptionRequest): Promise<void>;
  unsubscribe(request: SubscriptionRequest): Promise<void>;
  getLTP(symbol: string): Promise<number>;
  getCandle(request: CandleRequest): Promise<Candle>;
}
```

Implementations:

- `AngelProvider`
- `DhanProvider`
- `ZerodhaProvider`
- `UpstoxProvider`

Adding or switching providers must require configuration changes only, except when introducing a new adapter.

## Chapter 6: Broker Adapter

All execution brokers must implement a common broker interface.

```ts
interface Broker {
  login(credentials: BrokerCredentials): Promise<BrokerSession>;
  buy(order: OrderRequest): Promise<OrderResponse>;
  sell(order: OrderRequest): Promise<OrderResponse>;
  modify(order: ModifyOrderRequest): Promise<OrderResponse>;
  cancel(orderId: string): Promise<OrderResponse>;
  positions(): Promise<Position[]>;
  orders(): Promise<Order[]>;
}
```

Implementations:

- `DhanBroker`
- `AngelBroker`
- `ZerodhaBroker`
- `UpstoxBroker`

The execution engine must depend only on the `Broker` interface, never a concrete broker implementation.

## Chapter 7: Scanner Pipeline

```text
Load Watchlist
      |
      v
Get Live Candle
      |
      v
Market Filter
      |
      v
Gap Filter
      |
      v
Indicator Engine
      |
      v
Strategy Engine
      |
      v
Quality Filter
      |
      v
Risk Engine
      |
      v
Signal
```

The scanner pipeline is responsible for turning raw watchlist symbols and normalized market data into strategy-ready candidates.

## Chapter 8: Strategy Pipeline

```text
Market Trend
      |
      v
Gap Check
      |
      v
EMA Check
      |
      v
Quality
      |
      v
Risk
      |
      v
Generate BUY
      |
      v
Execution
```

The strategy pipeline must be deterministic, auditable, and versioned. A signal must include the strategy version that produced it.

## Chapter 9: Execution Pipeline

```text
BUY Signal
      |
      v
Check Paper Mode
      |
      +---- YES ----> Paper Order
      |
      NO
      |
      v
Real Broker
      |
      v
Market Order
      |
      v
SL
      |
      v
Target
      |
      v
Trailing
```

The execution pipeline routes the same normalized signal to either paper execution or real broker execution based on account mode and user configuration.

## Chapter 10: Paper Trading Engine

```text
Virtual Wallet
      |
      v
Virtual Positions
      |
      v
Virtual Orders
      |
      v
PnL
      |
      v
Reports
      |
      v
Analytics
```

Paper trading requires no broker. It should share the same strategy, risk, order lifecycle, reports, and analytics concepts as real trading wherever possible.

## Chapter 11: Real Trading Engine

```text
Angel Data
      |
      v
Scanner
      |
      v
Strategy
      |
      v
Risk
      |
      v
Dhan Broker
      |
      v
Market Order
      |
      v
Trade
```

The default real trading release uses Angel One for market data and Dhan for broker execution. This pairing must be configurable.

## Chapter 12: Database Modules

Initial core tables:

- `users`
- `roles`
- `permissions`
- `watchlists`
- `watchlist_symbols`
- `market_data_cache`
- `candles`
- `indicators`
- `strategies`
- `strategy_versions`
- `strategy_rules`
- `scanner_jobs`
- `signals`
- `signal_logs`
- `orders`
- `positions`
- `trades`
- `paper_wallets`
- `paper_orders`
- `paper_positions`
- `paper_trades`
- `broker_accounts`
- `market_provider_accounts`
- `risk_profiles`
- `notifications`
- `notification_logs`
- `audit_logs`
- `settings`
- `feature_flags`

Recommended additions for enterprise readiness:

- `tenants`
- `tenant_domains`
- `tenant_branding`
- `user_tenant_memberships`
- `broker_account_users`
- `configuration_profiles`
- `market_calendars`
- `market_sessions`
- `strategy_subscriptions`
- `execution_accounts`

## Chapter 13: White Label Architecture

Everything must be configurable:

- Company name
- Logo
- Theme
- Domain
- Colors
- Email
- Support contact
- Broker
- Market data provider
- Default strategy
- Default watchlist
- Language
- Timezone

No branding, provider, domain, support, or communication value should be hardcoded.

### White Label Configuration Flow

```text
Tenant
   |
   v
Brand Configuration
   |
   v
Domain + Theme + Communication Settings
   |
   v
Provider + Strategy + Watchlist Defaults
   |
   v
Runtime Application Experience
```

## Chapter 14: Enterprise Design Principles

The platform should follow these engineering principles:

- Clean Architecture
- SOLID principles
- Repository pattern
- Service layer
- Adapter pattern
- Factory pattern
- Strategy pattern
- Event-driven architecture
- Dependency injection
- Feature flags
- Plugin architecture
- Versioned APIs
- Configuration-first design

## Chapter 15: Enterprise Architecture Improvements

These improvements should be included before coding begins because they reduce migration risk, execution risk, and future refactoring.

### 1. Multi-Account Support

A user must be able to connect multiple broker accounts and choose which account executes trades.

Examples:

- Two Dhan accounts
- One Dhan account and one Angel account
- Separate paper and real execution accounts

Execution must always include an explicit execution account. The system must not assume one broker account per user.

### 2. Strategy Versioning

The two built-in strategies, 1% Breakout and EMA Pullback, should be immutable system strategies.

If a strategy is improved later, the platform must create a new version such as:

- `breakout1:v1`
- `breakout1:v2`
- `emapullback:v1`
- `emapullback:v2`

Existing users must be able to continue using older versions unless an administrator explicitly migrates them.

### 3. Market Calendar Service

The platform must know:

- NSE holidays
- Trading sessions
- Half-day sessions
- Pre-market windows
- Market open and close times

Scanners, scheduled jobs, auto square-off, and real order placement must be calendar-aware.

### 4. Configuration Profiles

Configuration should be grouped into named profiles instead of relying on one global configuration.

Required profiles:

- Development
- Paper Trading
- Live Trading
- Production

Profiles reduce operational mistakes when moving from testing to live trading.

### 5. Audit Everything

Every important action must be audit logged.

Examples:

- Strategy executed
- Signal generated
- Order placed
- Order rejected
- Settings changed
- Broker switched
- User login
- Risk validation failed
- Paper mode switched to real mode
- White label branding changed

Audit logs should include actor, tenant, timestamp, entity, action, previous value where applicable, new value where applicable, and request correlation ID.

