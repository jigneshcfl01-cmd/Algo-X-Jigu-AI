# Volume 1: Product Requirement Document

## Chapter 1: Project Vision

### Product Name

Algo X Jigu AI

### Edition

Enterprise White Label AI Algo Trading Platform

Version: 1.0 Enterprise Edition

## Objective

Develop an enterprise-grade white label AI-powered algo trading platform capable of supporting:

- Paper trading
- Real trading
- Multiple brokers
- Multiple market data providers
- Multiple strategies
- No-code strategy builder
- AI trading assistant
- Backtesting
- Replay engine
- White label SaaS
- Multi-tenant architecture

## Main Goal

Create a scalable trading platform that enables users to:

- Scan the NIFTY 500 market in real time.
- Automatically detect trading opportunities.
- Execute trades automatically or manually.
- Switch between paper trading and real trading.
- Build custom strategies without writing code.
- Connect multiple brokers.
- Configure market data providers.
- Operate under multiple brands through white labeling.

## Business Goals

The platform must support multiple commercial operating models.

### Model 1: Personal Trading

- Single user
- Individual trading workspace
- Paper or real trading mode

### Model 2: Small Team

- One company
- 10-50 users
- Shared team configuration
- Centralized reports and access control

### Model 3: Trading Academy

- Multiple students
- Paper trading
- Reports
- Student progress tracking

### Model 4: Broker Partner

- Broker-integrated platform
- Broker-specific onboarding
- Provider-specific execution and reporting

### Model 5: White Label SaaS

- Multiple companies
- Different domains
- Different branding
- Shared infrastructure
- Tenant-level configuration

## Target Users

### Retail Trader

- Beginner-friendly experience
- Paper trading support
- Simple dashboards and guided workflows

### Professional Trader

- Live trading
- Multiple strategies
- Broker connectivity
- Risk and capital controls

### Trading Academy

- Student accounts
- Paper trading
- Performance reports
- Controlled strategy access

### Portfolio Manager

- Multiple accounts
- Multiple brokers
- Portfolio-level visibility
- Capital allocation controls

### White Label Partner

- Own branding
- Own domain
- Own users
- Configurable broker, market data, strategy, theme, and communications

## Mandatory Core Features

The following features are mandatory for the enterprise release.

## Trading Modes

### Paper Trading

Paper trading must allow users to simulate trading without broker connectivity or real capital.

Required capabilities:

- Virtual balance
- Simulated orders
- Reports
- Analytics
- No broker required

### Real Trading

Real trading must support broker-integrated order execution using real capital.

Required capabilities:

- Real capital
- Broker integration
- Auto execution
- Auto stop loss
- Auto target
- Trailing stop

Users must be able to switch between paper trading and real trading with one click, subject to permissions and broker validation.

## Market Data Providers

### Default Provider

- Angel One

### Future Providers

- Dhan
- Zerodha
- Upstox
- Fyers
- Shoonya
- Any API-compatible provider

The provider must be configurable without changing trading strategy business logic.

## Order Execution Providers

### Default Provider

- Dhan

### Future Providers

- Angel One
- Zerodha
- Upstox
- Fyers
- Shoonya

The order provider must be configurable per tenant, account, or deployment model.

## Default Watchlist

The uploaded NIFTY 500 CSV will be used as the default watchlist.

Required capabilities:

- Enable symbol
- Disable symbol
- Import CSV
- Export CSV
- Custom watchlists
- F&O watchlist
- Sector watchlists

## Built-In Strategies

### Strategy 1: 1% Breakout

The 1% Breakout strategy must run exactly according to the approved strategy rules.

Mandatory conditions:

- Gap up
- EMA 9 greater than EMA 15
- EMA 9 rising
- EMA 15 rising
- Quality filter
- Risk filter
- Signal generation

### Strategy 2: EMA Pullback

The EMA Pullback strategy must run exactly according to the approved strategy rules.

Mandatory conditions:

- Gap up
- EMA trend
- EMA rising
- Quality filter
- Risk filter
- Signal generation

## Strategy Builder

Users must be able to build trading strategies without coding.

Supported rule categories:

- Indicators
- Price action
- Volume
- Candles
- Pattern rules
- Time rules
- Risk rules

The strategy builder must support unlimited conditions, subject to system performance limits and tenant configuration.

## Capital Allocation

### Default Configuration

| Setting | Default |
| --- | --- |
| Maximum open trades | 2 |
| Trade 1 allocation | 50% |
| Trade 2 allocation | 50% |
| Leverage | 5x |
| Order type | Market |
| Trading type | Intraday |

All values must be configurable in future releases or tenant-level settings.

## Order Types

### Default Release

- Market orders only

### Future Order Types

- Limit
- Stop loss
- Stop loss market

## Auto Square Off

### Default Time

- 3:15 PM

The square-off time must be configurable.

## Risk Management

The platform must include mandatory risk management controls.

Required controls:

- Daily loss limit
- Daily profit limit
- Position size
- Duplicate order check
- Maximum open trades
- Capital allocation
- Exposure control
- Broker validation

## AI Modules

The AI module roadmap must be future-ready.

Planned AI capabilities:

- Trade rating
- Confidence score
- Trade review
- AI journal
- AI summary
- News filter
- Market regime detection

## White Label Capabilities

The platform must be fully configurable for white label deployment.

Configurable areas:

- Logo
- Theme
- Colors
- Domain
- Language
- Email
- Telegram
- Broker
- Strategy
- Market data

White label configuration must not require changes to core business logic.

## Success Criteria

The first production release will be considered successful when:

- A user can connect the default market data provider, Angel One.
- A user can connect the default order provider, Dhan.
- The platform imports and scans the NIFTY 500 watchlist.
- The 1% Breakout strategy runs exactly according to the approved rules.
- The EMA Pullback strategy runs exactly according to the approved rules.
- Users can choose paper trading or real trading.
- Orders are placed as intraday market orders.
- Orders use the configured capital allocation, with a default of 50% plus 50%.
- Orders use the configured leverage setting, with a default of 5x.
- Signals, trades, logs, and reports are available in the dashboard.
- The platform remains white-label and provider-configurable without changing business logic.

## Initial Release Boundary

The initial release should prioritize a stable trading workflow over broad provider coverage.

Release 1.0 must prove:

- Watchlist ingestion
- Real-time scan workflow
- Strategy signal generation
- Paper trading execution
- Real broker execution through Dhan
- Angel One market data integration
- Risk validation before order placement
- Trade, signal, and order observability
- Tenant-level white label configuration

## Key Product Principles

### Provider Independence

Market data, order execution, broker identity, and strategy logic must be separated so that providers can be added or changed without rewriting trading rules.

### Trading Safety First

Every real order must pass risk validation, duplicate order checks, broker validation, and account-level capital checks before execution.

### White Label by Design

Branding, domain, provider, language, communication channels, and tenant settings must be configuration-driven from the beginning.

### Paper and Real Trading Parity

Paper trading and real trading must share the same signal, risk, strategy, and reporting flow wherever possible, with the execution adapter being the primary difference.

### Extensible Strategy Engine

Built-in strategies and no-code strategies must use a common rule engine so the platform can evolve without creating separate logic paths.
