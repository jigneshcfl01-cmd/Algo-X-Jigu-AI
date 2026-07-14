# Volume 7: Database Dictionary and Enterprise Data Model

Version: 1.0

## Chapter 1: Database Philosophy

The database must be:

- ACID compliant
- Normalized
- Scalable
- Versioned
- Multi-tenant ready
- White-label ready
- Audit friendly
- Analytics friendly

The data model must support paper trading, real trading, broker integrations, market data providers, scanner jobs, strategy versioning, risk profiles, reports, and future AI modules without breaking existing records.

## Chapter 2: Database Standards

| Standard | Value |
| --- | --- |
| Naming convention | `snake_case` |
| Primary key | `id UUID` |
| Foreign key | `table_name_id` |
| Created date | `created_at` |
| Updated date | `updated_at` |
| Deleted date | `deleted_at` |
| Soft delete | Yes |
| Audit | Yes |
| UUID | Yes |
| Timezone | UTC |

All timestamps must be stored in UTC. User-facing timezone conversion belongs in the application layer.

## Chapter 3: Users Table

Table: `users`

| Column | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | UUID | Yes | Primary key |
| `full_name` | VARCHAR(150) | Yes | User name |
| `email` | VARCHAR(255) | Yes | Unique email |
| `phone` | VARCHAR(20) | No | Mobile number |
| `password_hash` | TEXT | Yes | Encrypted password hash |
| `status` | ENUM | Yes | Active or inactive |
| `role_id` | UUID | Yes | User role |
| `tenant_id` | UUID | Yes | White label company |
| `timezone` | VARCHAR | Yes | User timezone |
| `language` | VARCHAR | Yes | User language |
| `created_at` | TIMESTAMP | Yes | Created date |
| `updated_at` | TIMESTAMP | Yes | Updated date |

Indexes:

- `users.email`
- `users.phone`
- `users.tenant_id`

## Chapter 4: Roles

Table: `roles`

Columns:

- `id`
- `name`
- `description`
- `permissions`
- `created_at`
- `updated_at`

Roles define platform, tenant, admin, trader, and viewer access levels.

## Chapter 5: White Label Company

Table: `tenants`

Columns:

- `id`
- `company_name`
- `logo`
- `domain`
- `theme`
- `support_email`
- `support_phone`
- `currency`
- `language`
- `timezone`
- `status`
- `created_at`
- `updated_at`

Relationship:

- One tenant can have many users.

## Chapter 6: Broker Accounts

Table: `broker_accounts`

Columns:

- `id`
- `user_id`
- `broker_name`
- `client_id`
- `encrypted_api_key`
- `encrypted_access_token`
- `status`
- `last_login`
- `created_at`
- `updated_at`

Supported brokers:

- Angel One
- Dhan
- Zerodha
- Upstox

Future:

- Unlimited broker adapters through plugin contracts.

## Chapter 7: Market Providers

Table: `market_providers`

Columns:

- `id`
- `provider`
- `status`
- `websocket_url`
- `rest_url`
- `priority`
- `created_at`
- `updated_at`

## Chapter 8: Watchlists

Table: `watchlists`

Columns:

- `id`
- `user_id`
- `name`
- `type`
- `description`
- `default`
- `created_at`
- `updated_at`

Table: `watchlist_symbols`

Columns:

- `id`
- `watchlist_id`
- `symbol`
- `exchange`
- `enabled`
- `priority`
- `created_at`

Default watchlist:

- NIFTY 500

## Chapter 9: Scanner Jobs

Table: `scanner_jobs`

Columns:

- `id`
- `user_id`
- `watchlist_id`
- `strategy_id`
- `status`
- `started_at`
- `finished_at`
- `records_scanned`
- `signals_found`
- `execution_time_ms`

## Chapter 10: Scanner Results

Table: `scanner_results`

Columns:

- `id`
- `scanner_job_id`
- `symbol`
- `strategy`
- `confidence`
- `status`
- `reason`
- `price`
- `created_at`

## Chapter 11: Indicators

Table: `indicator_values`

Columns:

- `id`
- `symbol`
- `timeframe`
- `ema9`
- `ema15`
- `vwap`
- `rsi`
- `macd`
- `atr`
- `adx`
- `supertrend`
- `volume`
- `created_at`

## Chapter 12: Strategy Master

Table: `strategies`

Columns:

- `id`
- `name`
- `type`
- `system_strategy`
- `version`
- `enabled`
- `created_at`

Table: `strategy_versions`

Columns:

- `id`
- `strategy_id`
- `version`
- `change_log`
- `published`
- `created_at`

Table: `strategy_rules`

Columns:

- `id`
- `strategy_version_id`
- `rule_name`
- `rule_json`
- `priority`
- `enabled`

## Chapter 13: Built-In Strategies

System strategy records:

| Strategy ID | Strategy | Editable | Cloneable |
| --- | --- | --- | --- |
| 1 | 1% Breakout | No | Yes |
| 2 | EMA Pullback | No | Yes |

Built-in strategies must be immutable. Any user modification must create a cloned custom strategy version.

## Chapter 14: Signals

Table: `signals`

Columns:

- `id`
- `symbol`
- `strategy_id`
- `strategy_version`
- `signal_type`
- `entry`
- `stoploss`
- `target1`
- `target2`
- `risk`
- `confidence`
- `market_provider`
- `order_provider`
- `status`
- `paper_trade`
- `created_at`

Indexes:

- `signals.symbol`
- `signals.status`
- `signals.strategy_id`
- `signals.created_at`

## Chapter 15: Orders

Table: `orders`

Columns:

- `id`
- `signal_id`
- `broker_account_id`
- `order_type`
- `side`
- `quantity`
- `price`
- `status`
- `broker_order_id`
- `filled_price`
- `filled_quantity`
- `created_at`
- `updated_at`

## Chapter 16: Positions

Table: `positions`

Columns:

- `id`
- `order_id`
- `symbol`
- `entry`
- `current_price`
- `sl`
- `target1`
- `target2`
- `quantity`
- `pnl`
- `status`
- `opened_at`
- `closed_at`

## Chapter 17: Trades

Table: `trades`

Columns:

- `id`
- `position_id`
- `entry_price`
- `exit_price`
- `gross_pnl`
- `net_pnl`
- `charges`
- `holding_time`
- `exit_reason`
- `created_at`

## Chapter 18: Paper Wallet

Table: `paper_wallet`

Columns:

- `id`
- `user_id`
- `balance`
- `used_margin`
- `available_margin`
- `equity`
- `created_at`

## Chapter 19: Paper Orders

Table: `paper_orders`

Columns:

- `id`
- `signal_id`
- `quantity`
- `entry`
- `sl`
- `target1`
- `target2`
- `status`
- `created_at`

## Chapter 20: Paper Positions

Table: `paper_positions`

Columns:

- `id`
- `paper_order_id`
- `current_price`
- `pnl`
- `status`
- `created_at`

## Chapter 21: Risk Profiles

Table: `risk_profiles`

Columns:

- `id`
- `user_id`
- `max_positions`
- `capital_split`
- `leverage`
- `daily_loss`
- `daily_profit`
- `max_trade`
- `trading_mode`
- `created_at`

Default risk settings:

| Setting | Default |
| --- | --- |
| Maximum positions | 2 |
| Capital split | 50% and 50% |
| Leverage | 5x |
| Intraday | Yes |

## Chapter 22: Notifications

Table: `notifications`

Columns:

- `id`
- `user_id`
- `channel`
- `title`
- `message`
- `status`
- `sent_at`

## Chapter 23: Audit Logs

Table: `audit_logs`

Columns:

- `id`
- `user_id`
- `action`
- `module`
- `entity`
- `entity_id`
- `ip`
- `device`
- `metadata_json`
- `created_at`

Every critical action must create an audit log.

## Chapter 24: Feature Flags

Table: `feature_flags`

Columns:

- `id`
- `name`
- `enabled`
- `tenant_id`
- `description`
- `created_at`

Examples:

- Paper trading
- Real trading
- Telegram
- AI
- Marketplace
- White label

## Chapter 25: Settings

Table: `settings`

Columns:

- `id`
- `tenant_id`
- `key`
- `value`
- `type`
- `updated_at`

No business logic should be hardcoded. All configurable values must come from settings or feature flags.

## Chapter 26: Relationships

Core relationship flow:

```text
Tenant
    |
    v
Users
    |
    v
Broker Accounts
    |
    v
Watchlists
    |
    v
Scanner
    |
    v
Signals
    |
    v
Orders
    |
    v
Positions
    |
    v
Trades
```

Paper trading relationship flow:

```text
Paper Trading
    |
    v
Paper Orders
    |
    v
Paper Positions
    |
    v
Paper Reports
```

## Chapter 27: Index Strategy

Indexes:

- `users.email`
- `users.phone`
- `signals.symbol`
- `signals.created_at`
- `orders.status`
- `positions.status`
- `trades.created_at`
- `watchlist_symbols.symbol`
- `scanner_results.symbol`
- `indicator_values.symbol`

Composite indexes:

- `(symbol, timeframe)`
- `(user_id, created_at)`
- `(strategy_id, created_at)`
- `(status, created_at)`

## Chapter 28: Partition Strategy

Recommended partitioning:

| Table Group | Partition |
| --- | --- |
| Trade tables | Monthly |
| Audit logs | Monthly |
| Market ticks | Daily |
| Market candles | Monthly |
| Signal history | Monthly |

Partitioning prevents large tables from degrading performance over time.

## Chapter 29: Retention Policy

| Data | Retention |
| --- | --- |
| Market ticks | 30 days |
| Market candles | Unlimited |
| Audit logs | 365 days |
| Signals | Unlimited |
| Trades | Unlimited |
| Reports | Unlimited |
| Errors | 180 days |

## Chapter 30: Enterprise Improvements

### 1. Event Store

In addition to relational tables, maintain an append-only event store for critical events such as signal created, order placed, and trade closed.

This enables future replay, diagnostics, and analytics.

### 2. Read Models

Separate write-optimized tables from read-optimized reporting views or materialized views to keep dashboards fast without affecting trading performance.

### 3. Symbol Master

Create a dedicated `symbols` table containing:

- NSE symbol
- ISIN
- Sector
- Industry
- F&O eligibility
- Lot size
- Tick size
- Exchange
- Active status

All watchlists and signals should reference this master instead of storing duplicated symbol metadata.

### 4. Broker Mapping

Add a `broker_symbol_mapping` table because the same instrument may use different identifiers across brokers.

This avoids hardcoding broker-specific symbols inside strategies.

### 5. Market Calendar

Create a `market_calendar` table with:

- Trading days
- Holidays
- Half-day sessions
- Session open and close times
- Special trading sessions

Scanner and scheduler jobs should always consult this table before starting.

## Chapter 31: Acceptance Criteria

The database design is complete when:

- Every core business entity has a dedicated table with documented fields.
- Relationships support multi-tenant, white-label, and multi-broker usage.
- Paper trading and real trading data remain logically separated while sharing common reporting concepts.
- Built-in strategies, 1% Breakout and EMA Pullback, are versioned, immutable, and cloneable.
- Default configuration supports Angel One market data.
- Default configuration supports Dhan order execution.
- Default configuration supports the NIFTY 500 watchlist.
- Default configuration supports intraday only.
- Default configuration supports market orders.
- Default configuration supports 5x leverage, configurable.
- Default configuration supports 50% plus 50% capital allocation, configurable.
- The schema is ready for future expansion without breaking existing data.

