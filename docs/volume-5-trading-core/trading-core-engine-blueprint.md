# Volume 5: Trading Core Engine Blueprint

Version: 1.0 Enterprise

## Chapter 1: Objective

The Trading Core Engine is responsible for the complete trading lifecycle.

Core responsibilities:

- Market analysis
- Scanner execution
- Strategy execution
- Risk management
- Capital allocation
- Order placement
- Paper trading
- Real trading
- Position management
- Exit management
- AI confidence
- Reports

The trading core must be deterministic, auditable, provider-configurable, and reusable across paper trading, backtesting, replay, and real trading.

## Chapter 2: Complete Trading Flow

```text
Market Open
    |
    v
Connect Market Data
    |
    v
Load Watchlist
    |
    v
Validate Market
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
Quality Filter
    |
    v
Risk Engine
    |
    v
Signal Engine
    |
    v
Paper / Real Decision
    |
    v
Capital Allocation
    |
    v
Order Execution
    |
    v
Position Manager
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
    |
    v
Reports
    |
    v
Analytics
```

## Chapter 3: Market Time Rules

| Rule | Time |
| --- | --- |
| Market open | 09:15 |
| Market close | 15:30 |
| Scanner active | 09:15 to 14:30 |
| Auto square off | 15:15 |
| Hard stop | 15:20 |
| Reports | 15:30 |

All trading time rules must be driven by the market calendar service so holidays, special sessions, and half-day sessions can be handled safely.

## Chapter 4: Market Filter

No strategy should execute until the market filter passes.

Mandatory market conditions:

| Condition | Required State |
| --- | --- |
| NIFTY EMA9 > EMA15 | Yes |
| BANKNIFTY EMA9 > EMA15 | Yes |
| Market open | Yes |
| Holiday | No |
| Trading time | Yes |
| Market data connected | Yes |
| Broker connected | Yes, for live trading |

If any mandatory condition fails:

```text
Condition Failed
    |
    v
No Trading
```

## Chapter 5: Scanner Engine

Default watchlist:

- NIFTY 500

Current scan universe:

- 500 stocks

Scanner loop:

```text
Load Watchlist
    |
    v
Download Latest Candle
    |
    v
Calculate Indicators
    |
    v
Apply Filters
    |
    v
Run Strategies
    |
    v
Generate Signal
```

## Chapter 6: Indicator Engine

Supported indicators:

- EMA
- VWAP
- RSI
- MACD
- ATR
- ADX
- Supertrend
- CPR
- Volume
- Average volume
- Moving average
- Price action

Future:

- Unlimited indicator plugins, subject to system limits and plugin contracts

## Chapter 7: Built-In Strategies

The platform has exactly two initial built-in strategies:

- 1% Breakout
- EMA Pullback

Built-in strategy rules:

- Cannot be deleted.
- Can be cloned.
- Can be versioned.
- System versions are immutable.
- User edits must create custom cloned versions.

## Chapter 8: Strategy 1 - 1% Breakout

### Locked Rules

```text
Previous Close
    |
    v
Gap Up Mandatory
    |
    v
EMA9 > EMA15 Mandatory
    |
    v
EMA9 Rising Mandatory
    |
    v
EMA15 Rising Mandatory
    |
    v
Minimum 4 Candles
    |
    v
First Candle Open Above Previous Close
    |
    v
First Candle Range < 1%
    |
    v
Second Candle Low Not Below First Candle Low
    |
    v
Breakout Level = First Candle Body High
    |
    v
Third/Fourth Candle Close Above Breakout
    |
    v
Entry = Breakout Candle Close
    |
    v
SL = Breakout Candle Low
    |
    v
Risk = Entry - SL
    |
    v
Target 1 = 3R
    |
    v
Target 2 = 4R
    |
    v
Quality Filter
    |
    v
Risk Engine
    |
    v
BUY Signal
```

This is a system strategy. Users cannot edit the locked system rules. Users may clone it to create a custom version.

## Chapter 9: Strategy 2 - EMA Pullback

### Locked Rules

```text
Minimum 12 Candles
    |
    v
EMA9 > EMA15
    |
    v
Latest Close > EMA15
    |
    v
EMA9 Rising
    |
    v
EMA15 Rising
    |
    v
EMA9 Slope > 0.12%
    |
    v
EMA15 Slope > 0.08%
    |
    v
Impulse > 1%
    |
    v
Pullback Above EMA15
    |
    v
Pullback High
    |
    v
Breakout
    |
    v
Entry = Close
    |
    v
SL = Low
    |
    v
Target = 2.5R
    |
    v
Target = 3R
    |
    v
Quality Filter
    |
    v
Risk Engine
    |
    v
BUY Signal
```

This is a system strategy. Users cannot edit the locked system rules. Users may clone it to create a custom version.

## Chapter 10: Quality Filter

Common quality checks:

- Liquidity
- Volume
- Average volume
- Spread
- ATR
- EMA distance
- Risk reward
- Price range
- Turnover
- No circuit stock
- No penny stock
- No huge candle

Quality filter values must be configurable.

## Chapter 11: Signal Engine

Signal states:

- Pending
- Validated
- Rejected
- Paper
- Live
- Completed
- Cancelled
- Expired

Every signal must include strategy ID, strategy version, symbol, timestamp, source scanner job, rule evaluation result, quality result, risk result, and execution mode.

## Chapter 12: Paper Trading

Default virtual capital:

- INR 100000

Paper trading capabilities:

- Virtual capital
- Virtual orders
- Virtual positions
- Virtual PnL
- Virtual analytics
- No broker required

Paper trading must share the same scanner, strategy, quality, signal, and risk logic as live trading wherever possible.

## Chapter 13: Real Trading

Default configuration:

- Market data: Angel One
- Order execution: Dhan

Future:

- Configurable market data provider
- Configurable broker
- Configurable account selection

Real trading must never bypass risk checks, duplicate order checks, broker validation, or audit logging.

## Chapter 14: Capital Engine

Default:

| Setting | Value |
| --- | --- |
| Maximum positions | 2 |
| Trade 1 allocation | 50% |
| Trade 2 allocation | 50% |
| Leverage | 5x |
| Order type | Market orders only |

Future:

- Configurable maximum positions
- Configurable allocation
- Configurable leverage
- Configurable order types
- Configurable tenant and user overrides

## Chapter 15: Quantity Formula

```text
Available Capital
    |
    v
50%
    |
    v
x 5
    |
    v
Divide by Current Market Price
    |
    v
Round to Broker Lot Rules
    |
    v
BUY
```

Broker-specific quantity validation must happen before order placement.

## Chapter 16: Order Engine

```text
Signal
    |
    v
Risk Passed
    |
    v
Paper?
    |
    +---- YES ----> Paper Order
    |
    NO
    |
    v
Market BUY
    |
    v
Broker Response
    |
    v
Position
    |
    v
Monitor
```

The order engine must use idempotency keys to prevent duplicate orders during retries or worker restarts.

## Chapter 17: Position Manager

The position manager tracks:

- Entry
- Stop loss
- Target
- PnL
- Trailing stop
- Status
- Holding time

Positions must be linked to signals, orders, trades, strategy versions, and execution accounts.

## Chapter 18: Exit Engine

Exit conditions:

- Stop loss
- Target 1
- Target 2
- Trailing stop loss
- Manual exit
- Auto square off
- Emergency stop
- Broker failure

All exits must create auditable events.

## Chapter 19: Trailing Stop

Default trailing behavior:

```text
After Target 1
    |
    v
Move SL
    |
    v
Trail
    |
    v
Target 2
```

Future trailing methods:

- ATR trail
- EMA trail
- Supertrend trail

## Chapter 20: Risk Engine

Default and configurable risk rules:

| Rule | Default / Status |
| --- | --- |
| Maximum open positions | 2 |
| Capital allocation | 50% and 50% |
| Daily loss | Configurable |
| Daily profit | Configurable |
| Maximum signals | Configurable |
| Duplicate trades | Blocked |
| Exposure | Configurable |
| Sector exposure | Future |

Risk checks must run before any real broker order is placed.

## Chapter 21: Paper to Live Switch

```text
One Click
    |
    v
Paper
    |
    v
Live
    |
    v
Confirmation
    |
    v
Broker Validation
    |
    v
Trading Enabled
```

Switching to live trading must require confirmation, broker validation, permissions, and audit logging.

## Chapter 22: Order Lifecycle

```text
Created
    |
    v
Validated
    |
    v
Placed
    |
    v
Accepted
    |
    v
Filled
    |
    v
Running
    |
    v
Target
    |
    v
Exit
    |
    v
Closed
    |
    v
Report
```

## Chapter 23: Signal Lifecycle

```text
Scanner
    |
    v
Signal
    |
    v
Validation
    |
    v
Quality
    |
    v
Risk
    |
    v
Paper
    |
    v
Live
    |
    v
Closed
    |
    v
Analytics
```

## Chapter 24: Backtesting Engine

```text
Historical Data
    |
    v
Strategy
    |
    v
PnL
    |
    v
Drawdown
    |
    v
Win Rate
    |
    v
Reports
```

The same strategy code should be reusable for backtesting and live trading to avoid inconsistencies.

## Chapter 25: Replay Engine

```text
Replay
    |
    v
Historical Candles
    |
    v
Scanner
    |
    v
Strategy
    |
    v
Orders
    |
    v
PnL
```

Replay is used for testing, training, debugging, and strategy validation.

## Chapter 26: AI Layer

AI capabilities:

- AI confidence score from 0 to 100
- AI trade review
- AI journal
- AI summary
- AI risk notes
- AI performance insights

AI must never place trades directly. AI provides analysis and recommendations that feed into the trading workflow.

## Chapter 27: Emergency Controls

Emergency controls:

- Emergency stop
- Pause scanner
- Pause auto trading
- Broker disconnect
- Square off all positions
- Paper-only mode

Emergency controls must be available from the dashboard and must be audited.

## Chapter 28: Trading Modes

Supported trading modes:

- Paper trading
- Real trading
- Paper plus signal only
- Signal only
- Backtesting

The selected mode must be visible across scanner, signals, orders, positions, and reports.

## Chapter 29: Audit Trail

Every important trading event must be stored:

- Scanner started
- Scanner finished
- Signal generated
- Signal rejected
- Paper order placed
- Real order placed
- Order modified
- Order exited
- Settings changed
- Broker switched

Audit records must include tenant, user, account, correlation ID, event type, timestamp, and relevant before/after data where applicable.

## Chapter 30: Enterprise Enhancements

### 1. Market Regime Detection

Classify the market as:

- Trending
- Sideways
- High volatility
- Low volatility

Strategies can be enabled or disabled based on the detected regime.

### 2. Confidence-Based Execution

Instead of executing every valid signal, allow confidence-based configuration.

Example:

| Confidence | Action |
| --- | --- |
| 90 or above | Auto trade |
| 70 to 89 | Telegram alert only |
| Below 70 | Ignore |

### 3. Strategy Cooldown

After a strategy generates a trade on a symbol, prevent another trade on the same symbol for a configurable cooldown period.

Example:

- 30 minutes

### 4. Trade Journal Automation

After every closed trade, automatically generate a journal entry with:

- Entry reason
- Exit reason
- Strategy used
- Screenshots, future
- PnL
- Lessons learned

### 5. Recovery Mode

If the application restarts during market hours, it should reconnect to:

- Market data
- Broker
- Open positions
- Pending orders
- Active scanner jobs

The system must resume operations safely without creating duplicate orders.

## Chapter 31: Acceptance Criteria

The Trading Core is complete when:

- The 1% Breakout and EMA Pullback strategies execute exactly according to the locked rules.
- Only buy intraday trades are placed.
- Default execution uses Angel One for market data and Dhan for order placement, with both providers configurable.
- Orders use market order, 5x leverage configurable, and 50% plus 50% capital allocation configurable.
- The same strategy engine works for paper trading, backtesting, and real trading.
- Risk, quality, signal, and order lifecycles are fully auditable.
- The system can safely pause, recover, and continue trading after interruptions.

