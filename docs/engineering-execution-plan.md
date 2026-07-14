# AlgoX AI Engineering Execution Plan

Official implementation roadmap from the current state through production release.

Current completed phases:

- Phase 0: Repository Bootstrap
- Phase 1: Authentication
- Phase 2: White Label Foundation
- Phase 3: Market Data SDK Foundation

This roadmap intentionally contains planning only. It does not include implementation code.

## Roadmap Format

Each phase contains:

- Phase number
- Objective
- Dependencies
- Folders
- Files to create
- Database changes
- APIs
- Backend tasks
- Frontend tasks
- Tests
- Acceptance criteria
- Estimated complexity
- Estimated completion order

Complexity scale:

- S: small
- M: medium
- L: large
- XL: extra large

## Milestone 1: Broker SDK and Provider Foundation

| Phase | Objective | Dependencies | Folders | Files to Create | Database Changes | APIs | Backend Tasks | Frontend Tasks | Tests | Acceptance Criteria | Complexity | Order |
| ---: | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---: |
| 4 | Broker SDK contract | 0-3 | `packages/broker-sdk`, `apps/api/app/domain/broker` | broker contracts, schemas | none | none | Define broker interface | none | contract tests | Trading engine can depend on broker interface only | M | 4 |
| 5 | Dhan broker adapter shell | 4 | `plugins/dhan`, `apps/api/app/infrastructure/broker` | dhan adapter, registry | none | none | Add configurable Dhan adapter shell | none | adapter tests | Dhan is default execution provider by config | M | 5 |
| 6 | Broker provider APIs | 4-5 | `apps/api/app/interfaces/http` | broker router | none | `/api/v1/brokers/*` | List, health, connect, disconnect shell | status placeholder | API tests | Broker APIs expose provider status without live orders | M | 6 |
| 7 | Broker account model plan | 4-6 | `docs/database`, `apps/api/alembic` | broker schema ref | `broker_accounts`, `broker_tokens` planned | none | Define encrypted token storage plan | none | schema review | Broker credentials design is documented | S | 7 |
| 8 | Broker credential security design | 7 | `docs/security`, `apps/api/app/core` | secrets policy note | none | none | Define encryption boundary | none | security checklist | No broker secret plaintext path exists | M | 8 |
| 9 | Provider registry abstraction | 4-8 | `apps/api/app/infrastructure/provider` | provider registry docs | none | none | Unify market and broker provider registry pattern | none | unit tests | Providers are discoverable by type | M | 9 |
| 10 | Plugin manifest contract | 9 | `packages/common`, `plugins` | manifest schema docs | none | none | Define plugin metadata contract | none | schema tests | Every plugin can declare type/version/permissions | M | 10 |
| 11 | Plugin compatibility checker plan | 10 | `apps/api/app/domain/plugin` | compatibility service plan | none | none | Define platform/plugin version rules | admin placeholder | unit tests | Incompatible plugins can be rejected | M | 11 |
| 12 | SDK error taxonomy | 4-11 | `packages/common` | error catalog | none | none | Standardize provider errors | none | unit tests | SDK errors map to API error contract | S | 12 |
| 13 | Provider health model | 4-12 | `apps/api/app/domain/provider` | health schemas | none | `/api/v1/providers/health` | Normalize provider health | dashboard stub | API tests | Market and broker health share status model | M | 13 |
| 14 | Provider configuration profile | 13 | `configs`, `apps/api/app/core` | provider config docs | `settings` use | none | Map provider defaults to settings | settings stub | config tests | Provider can be changed without code edits | M | 14 |
| 15 | Milestone 1 certification | 4-14 | `tests`, `docs` | milestone report | none | none | Review contracts and gaps | none | regression | Broker/provider foundation approved | S | 15 |

## Milestone 2: Database Foundation and Data Model

| Phase | Objective | Dependencies | Folders | Files to Create | Database Changes | APIs | Backend Tasks | Frontend Tasks | Tests | Acceptance Criteria | Complexity | Order |
| ---: | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---: |
| 16 | Alembic production setup | 0-15 | `apps/api/alembic` | env, script template | migration framework | none | Configure migration workflow | none | migration smoke | Migrations run locally and in CI | M | 16 |
| 17 | Tenant schema migration | 16 | `apps/api/alembic/versions` | tenant migration | `tenants`, branding, themes | none | Convert ref SQL to migration | none | migration tests | Phase 2 schema migrates cleanly | M | 17 |
| 18 | Auth schema migration | 16 | `apps/api/alembic/versions` | auth migration | users, roles, sessions, refresh tokens | none | Convert ref SQL to migration | none | migration tests | Phase 1 schema migrates cleanly | M | 18 |
| 19 | Audit schema migration | 17-18 | `apps/api/alembic/versions` | audit migration | `audit_logs`, `activity_logs` | none | Add immutable audit base | audit viewer placeholder | DB tests | Critical actions can be audited | M | 19 |
| 20 | Settings schema hardening | 17 | `apps/api/alembic/versions` | settings migration | typed settings indexes | settings APIs | Add tenant-scoped settings service | settings UI stub | API tests | Settings are tenant-scoped and typed | M | 20 |
| 21 | Feature flag service | 17 | `apps/api/app/domain/feature_flags` | service, repository | existing flags | `/api/v1/feature-flags` | Add flag read/write service | admin flags screen stub | API tests | Feature flags are tenant-scoped | M | 21 |
| 22 | Symbol master schema | 16 | `apps/api/alembic/versions` | symbols migration | `symbols` | none | Define canonical instruments | none | DB tests | Watchlists reference symbol master | L | 22 |
| 23 | Broker symbol mapping schema | 22 | `apps/api/alembic/versions` | mapping migration | `broker_symbol_mappings` | none | Map broker-specific identifiers | none | DB tests | Broker symbol differences are isolated | M | 23 |
| 24 | Watchlist schema migration | 22 | `apps/api/alembic/versions` | watchlist migration | `watchlists`, `watchlist_symbols` | none | Normalize watchlists | none | DB tests | NIFTY 500 import target exists | M | 24 |
| 25 | Market data schema migration | 22 | `apps/api/alembic/versions` | market migration | providers, ticks, candles, cache | none | Add market persistence model | none | DB tests | Market data storage is partition-ready | L | 25 |
| 26 | Strategy schema migration | 16 | `apps/api/alembic/versions` | strategy migration | strategies, versions, rules | none | Add immutable strategy model | none | DB tests | Built-ins can be versioned and cloned | L | 26 |
| 27 | Signal schema migration | 26 | `apps/api/alembic/versions` | signal migration | signals, logs, history | none | Add signal lifecycle persistence | none | DB tests | Signals are auditable and version-linked | M | 27 |
| 28 | Orders schema migration | 23,27 | `apps/api/alembic/versions` | order migration | orders, events, logs | none | Add order lifecycle persistence | none | DB tests | Orders link to signal/broker account | L | 28 |
| 29 | Positions and trades schema | 28 | `apps/api/alembic/versions` | position/trade migration | positions, trades, ledger | none | Add immutable trade ledger base | none | DB tests | Trade reporting can derive from ledger | L | 29 |
| 30 | Paper trading schema | 27 | `apps/api/alembic/versions` | paper migration | wallets, orders, positions, trades | none | Add paper trading persistence | none | DB tests | Paper and live are logically separated | M | 30 |
| 31 | Risk schema | 17,26 | `apps/api/alembic/versions` | risk migration | risk_profiles, risk_events | none | Add tenant/user risk profiles | none | DB tests | Risk config persists per tenant/user | M | 31 |
| 32 | Notification schema | 17 | `apps/api/alembic/versions` | notification migration | notifications, logs | none | Add notification persistence | none | DB tests | Notification audit trail exists | S | 32 |
| 33 | AI schema | 27,29 | `apps/api/alembic/versions` | ai migration | ai_confidence, journal, regime | none | Add advisory AI persistence | none | DB tests | AI output is auditable/versioned | M | 33 |
| 34 | Market calendar schema | 22 | `apps/api/alembic/versions` | calendar migration | market_calendar, sessions | none | Add NSE calendar storage | none | DB tests | Scheduler can query trading days | M | 34 |
| 35 | Partitioning strategy migration | 25,27,29 | `apps/api/alembic/versions` | partition notes/migration | ticks/signals/audit partitions | none | Add partition policy | none | DB tests | Large tables have growth strategy | L | 35 |
| 36 | Read model plan | 27-35 | `docs/database` | read model spec | materialized views planned | reports APIs later | Define reporting projections | none | design review | Dashboard reads do not affect writes | M | 36 |
| 37 | Database seed framework | 16-36 | `apps/api/app/infrastructure/seed` | seed runners | seed data | admin seed API later | Seed roles, flags, strategies | none | seed tests | Fresh database can bootstrap safely | M | 37 |
| 38 | DB milestone certification | 16-37 | `tests`, `docs` | DB certification report | all core schemas | none | Validate migration order | none | full migration tests | Database foundation approved | M | 38 |

## Milestone 3: Platform Services, Events, Audit, and Reliability

| Phase | Objective | Dependencies | Folders | Files to Create | Database Changes | APIs | Backend Tasks | Frontend Tasks | Tests | Acceptance Criteria | Complexity | Order |
| ---: | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---: |
| 39 | Event contract package | 12,19 | `packages/common`, `apps/api/app/domain/events` | event schemas | none | none | Define internal event envelope | none | unit tests | Events carry correlation and tenant IDs | M | 39 |
| 40 | Correlation middleware | 39 | `apps/api/app/interfaces/http` | middleware | none | all APIs | Add request/correlation IDs | none | API tests | Every response includes trace metadata | M | 40 |
| 41 | Audit service | 19,40 | `apps/api/app/domain/audit` | service, repository | audit writes | `/api/v1/audit` read later | Write audit events | admin audit stub | unit tests | Critical API actions write audit logs | M | 41 |
| 42 | Idempotency service | 28,39 | `apps/api/app/domain/idempotency` | service, repository | idempotency keys | none | Prevent duplicate mutations | none | unit tests | Duplicate order-capable requests are safe | L | 42 |
| 43 | Redis client foundation | 0,39 | `apps/api/app/infrastructure/redis` | redis client | none | health later | Configure Upstash/local Redis boundary | none | integration tests | Redis access is injectable | M | 43 |
| 44 | Event bus abstraction | 39,43 | `apps/api/app/domain/events` | bus interface | none | none | Publish/subscribe abstraction | none | unit tests | Services use event bus interface | M | 44 |
| 45 | Redis event bus adapter | 44 | `apps/api/app/infrastructure/events` | redis bus adapter | none | none | Implement Redis-backed bus | none | integration tests | Events can publish and consume locally | L | 45 |
| 46 | Queue abstraction | 43 | `apps/api/app/domain/queue` | queue interface | none | none | Define job contract | none | unit tests | Workers are queue-agnostic | M | 46 |
| 47 | Worker runtime shell | 46 | `apps/worker` | worker app | none | health | Start worker process boundary | none | worker smoke | Worker boots without business jobs | M | 47 |
| 48 | Scheduler runtime shell | 34,46 | `apps/scheduler` | scheduler app | none | health | Start APScheduler boundary | none | scheduler smoke | Scheduler respects market calendar stub | M | 48 |
| 49 | Distributed lock service | 43 | `apps/api/app/domain/locks` | lock service | none | none | Redis lock abstraction | none | unit tests | Scanner/scheduler locks are possible | M | 49 |
| 50 | Retry policy package | 44,46 | `packages/common` | retry policy | none | none | Define retry/backoff/DLQ rules | none | unit tests | Failures have consistent retry behavior | S | 50 |
| 51 | DLQ foundation | 46,50 | `apps/api/app/domain/dlq` | DLQ service | dlq table optional | admin DLQ later | Move failed jobs to DLQ | admin stub | unit tests | Failed jobs do not block queues | M | 51 |
| 52 | Health service aggregator | 13,43,47,48 | `apps/api/app/domain/health` | health service | none | `/api/v1/system/health` | Aggregate API/DB/Redis/provider health | status widget later | API tests | System health has service-level status | M | 52 |
| 53 | Structured logging standard | 40 | `apps/api/app/core/logging` | logging config | none | none | JSON logs with correlation IDs | none | unit tests | Logs never include secrets | S | 53 |
| 54 | Error catalog implementation | 12,40 | `packages/common`, `apps/api` | error registry | none | all APIs | Map domain errors to API response | none | API tests | Errors are standardized | M | 54 |
| 55 | Reliability milestone certification | 39-54 | `tests`, `docs` | reliability report | none | none | Validate event/retry/audit health | none | integration tests | Reliability foundation approved | M | 55 |

## Milestone 4: Watchlists, Symbol Master, and Market Calendar

| Phase | Objective | Dependencies | Folders | Files to Create | Database Changes | APIs | Backend Tasks | Frontend Tasks | Tests | Acceptance Criteria | Complexity | Order |
| ---: | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---: |
| 56 | Symbol repository/service | 22 | `apps/api/app/domain/symbols` | repo, service | symbols use | `/api/v1/symbols` | CRUD/read symbol master | symbol admin stub | API tests | Symbols are canonical and searchable | M | 56 |
| 57 | NIFTY 500 import spec | 24,56 | `watchlists`, `docs` | CSV contract | none | none | Define import validation | upload UI later | fixture tests | CSV format is stable | S | 57 |
| 58 | NIFTY 500 seed importer | 24,56,57 | `apps/api/app/domain/watchlists` | importer | watchlist rows | admin import API later | Import default watchlist | none | importer tests | NIFTY 500 seed imports idempotently | M | 58 |
| 59 | Watchlist repository/service | 24,58 | `apps/api/app/domain/watchlists` | repo, service | watchlists use | `/api/v1/watchlists` | CRUD watchlists/symbols | watchlist list stub | API tests | Users can manage watchlists | M | 59 |
| 60 | Watchlist enable/disable | 59 | same | service methods | update symbols | watchlist symbol APIs | Enable/disable symbols | toggles later | API tests | Disabled symbols are excluded from scans | S | 60 |
| 61 | Watchlist import/export APIs | 59 | same | import/export handlers | none | import/export endpoints | CSV import/export | upload/download UI later | API tests | CSV roundtrip works | M | 61 |
| 62 | Sector watchlist support | 56,59 | same | sector service | none | sector filters | Build sector watchlists | sector UI later | API tests | Sector watchlists are generated | M | 62 |
| 63 | F&O watchlist support | 56,59 | same | fno service | none | fno filters | Mark F&O eligible symbols | fno UI later | API tests | F&O watchlist is supported | S | 63 |
| 64 | Broker symbol mapping service | 23,56 | `apps/api/app/domain/broker_symbols` | repo, service | mappings use | mapping APIs | Resolve provider symbols | admin mapping UI later | unit tests | Broker symbols never hardcoded | M | 64 |
| 65 | Market calendar service | 34 | `apps/api/app/domain/calendar` | repo, service | calendar use | `/api/v1/calendar` | Trading day/session lookup | calendar status widget later | API tests | Market closed days block scanners | M | 65 |
| 66 | NSE holiday import plan | 65 | `docs`, `configs` | holiday source spec | calendar seed | none | Define trusted holiday import | none | review | Holiday updates are controlled | S | 66 |
| 67 | Trading session validator | 65 | `apps/api/app/domain/calendar` | validator | none | none | Validate 09:15-15:30 rules | none | unit tests | Trading windows are enforced | M | 67 |
| 68 | Auto square-off time service | 65,67 | `apps/api/app/domain/calendar` | square-off service | settings use | none | Resolve tenant square-off time | settings later | unit tests | 15:15 default is configurable | S | 68 |
| 69 | Watchlist frontend shell | 59-63 | `apps/web/app/watchlists` | pages/components | none | consume APIs | none | list/import/export UI shell | UI smoke later | Watchlist navigation exists | M | 69 |
| 70 | Calendar/status frontend shell | 65-68 | `apps/web/components` | market status component | none | consume APIs | none | market open/closed indicator | UI smoke | Trading status is visible | S | 70 |
| 71 | Watchlist milestone certification | 56-70 | `tests`, `docs` | certification report | none | none | Validate symbols/watchlists/calendar | UI review | regression | Watchlist/calendar foundation approved | M | 71 |

## Milestone 5: Indicator Engine

| Phase | Objective | Dependencies | Folders | Files to Create | Database Changes | APIs | Backend Tasks | Frontend Tasks | Tests | Acceptance Criteria | Complexity | Order |
| ---: | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---: |
| 72 | Indicator SDK contract | 12,25 | `packages/indicator-sdk`, `apps/api/app/domain/indicators` | contracts | none | none | Define calculate/update/reset | none | contract tests | Indicators are plugin-ready | M | 72 |
| 73 | Candle model normalizer | 25,72 | `apps/api/app/domain/market_data` | candle normalizer | candles use | none | Normalize provider candles | none | unit tests | Indicators consume normalized candles | M | 73 |
| 74 | EMA implementation | 72,73 | `apps/api/app/domain/indicators` | ema module | indicator values later | none | EMA 9/15 calculation | none | golden tests | EMA matches reference tolerance | M | 74 |
| 75 | VWAP implementation | 72,73 | same | vwap module | none | none | VWAP calculation | none | golden tests | VWAP matches reference tolerance | M | 75 |
| 76 | RSI implementation | 72,73 | same | rsi module | none | none | RSI calculation | none | golden tests | RSI matches reference tolerance | M | 76 |
| 77 | MACD implementation | 72,73 | same | macd module | none | none | MACD calculation | none | golden tests | MACD matches reference tolerance | M | 77 |
| 78 | ATR implementation | 72,73 | same | atr module | none | none | ATR calculation | none | golden tests | ATR matches reference tolerance | M | 78 |
| 79 | ADX implementation | 72,73 | same | adx module | none | none | ADX calculation | none | golden tests | ADX matches reference tolerance | M | 79 |
| 80 | Supertrend implementation | 72,73,78 | same | supertrend module | none | none | Supertrend calculation | none | golden tests | Supertrend matches reference tolerance | M | 80 |
| 81 | CPR implementation | 72,73 | same | cpr module | none | none | CPR calculation | none | golden tests | CPR matches reference tolerance | S | 81 |
| 82 | Volume indicators | 72,73 | same | volume module | none | none | Volume/average volume | none | golden tests | Volume filters are calculable | S | 82 |
| 83 | Indicator cache service | 25,72-82 | `apps/api/app/domain/indicators` | cache service | indicator cache | none | Cache indicator values | none | unit tests | Repeated scans reuse calculations | M | 83 |
| 84 | Indicator persistence | 25,83 | same | repository | indicator_values use | none | Store indicator snapshots | none | DB tests | Indicator history can be audited | M | 84 |
| 85 | Indicator API | 84 | `apps/api/app/interfaces/http` | indicator router | none | `/api/v1/indicators` | Read indicator snapshots | chart UI later | API tests | Indicators can be inspected | M | 85 |
| 86 | Indicator golden datasets | 72-85 | `tests/fixtures` | indicator fixtures | none | none | Add reference candles | none | golden suite | Indicator behavior is reproducible | M | 86 |
| 87 | Indicator milestone certification | 72-86 | `tests`, `docs` | certification report | none | none | Validate all indicator outputs | none | regression | Indicator engine approved | M | 87 |

## Milestone 6: Scanner Engine

| Phase | Objective | Dependencies | Folders | Files to Create | Database Changes | APIs | Backend Tasks | Frontend Tasks | Tests | Acceptance Criteria | Complexity | Order |
| ---: | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---: |
| 88 | Scanner SDK contract | 44,59,72 | `packages/scanner-sdk`, `apps/api/app/domain/scanner` | scanner contracts | none | none | Define scan pipeline contract | none | contract tests | Scanner depends on abstractions | M | 88 |
| 89 | Scanner job repository | 38,88 | `apps/api/app/domain/scanner` | repo | scanner_jobs/results use | none | Persist jobs/results | none | DB tests | Scanner runs are auditable | M | 89 |
| 90 | Scanner service shell | 88,89 | same | service | scanner rows | none | Start/stop/status logic | none | unit tests | Scanner state machine exists | M | 90 |
| 91 | Scanner APIs | 90 | `apps/api/app/interfaces/http` | scanner router | none | `/api/v1/scanner/*` | Expose start/stop/status | scanner page later | API tests | Scanner can be controlled by API | M | 91 |
| 92 | Watchlist scan loader | 59,90 | `apps/api/app/domain/scanner` | loader | none | none | Load enabled symbols only | none | unit tests | Disabled symbols are skipped | M | 92 |
| 93 | Market calendar gate | 65,90 | same | gate | none | none | Block scans when market closed | status UI later | unit tests | Scans never run on holidays | M | 93 |
| 94 | Market trend filter | 74,90 | same | market filter | none | none | NIFTY/BANKNIFTY EMA gate | none | unit tests | Strategy execution waits for market filter | M | 94 |
| 95 | Gap filter | 73,90 | same | gap filter | none | none | Gap up/down detection | filter UI later | unit tests | Gap filters are deterministic | M | 95 |
| 96 | EMA filter | 74,90 | same | ema filter | none | none | EMA9 > EMA15 checks | filter UI later | unit tests | EMA trend filters are deterministic | M | 96 |
| 97 | Volume/liquidity prefilter | 82,90 | same | volume filter | none | none | Liquidity and volume gates | filter UI later | unit tests | Illiquid symbols can be rejected | M | 97 |
| 98 | Scanner ranking model | 90,95-97 | same | ranking service | scanner_results use | none | Rank candidates | scanner UI later | unit tests | Candidates are consistently ranked | M | 98 |
| 99 | Scanner event publishing | 44,90 | same | scanner events | signal candidate events | websocket later | Emit progress/completed events | progress UI later | integration tests | Scanner events are emitted | M | 99 |
| 100 | Scanner worker job | 47,90-99 | `apps/worker` | scanner worker | scanner jobs use | none | Run scans asynchronously | none | worker tests | Scanner does not block API | L | 100 |
| 101 | Scanner distributed lock | 49,100 | same | lock integration | none | none | Prevent duplicate scanner runs | none | integration tests | One scan per scope runs at a time | M | 101 |
| 102 | Scanner scheduler | 48,65,100 | `apps/scheduler` | scheduled scanner job | none | none | Calendar-aware scheduled scans | none | scheduler tests | Scanner runs only in active window | L | 102 |
| 103 | Scanner frontend page | 91 | `apps/web/app/scanner` | page, table shell | none | consume scanner APIs | none | scanner status/table shell | UI smoke | Scanner navigation and state visible | M | 103 |
| 104 | Scanner filters UI | 95-98,103 | same | filter components | none | consume filters later | none | gap/EMA/sector/risk controls | UI smoke | Filters are represented in UI | M | 104 |
| 105 | Scanner logs UI | 89,99,103 | same | log panel | none | consume logs later | none | scan progress/log display | UI smoke | Scanner logs are visible | S | 105 |
| 106 | Scanner performance baseline | 100-102 | `tests/performance` | perf test | none | none | Measure NIFTY 500 scan target | none | perf smoke | Scan duration is measurable | M | 106 |
| 107 | Scanner milestone certification | 88-106 | `tests`, `docs` | certification report | none | none | Validate scanner pipeline | UI review | regression | Scanner foundation approved | L | 107 |

## Milestone 7: Strategy Engine and Built-In Strategies

| Phase | Objective | Dependencies | Folders | Files to Create | Database Changes | APIs | Backend Tasks | Frontend Tasks | Tests | Acceptance Criteria | Complexity | Order |
| ---: | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---: |
| 108 | Strategy SDK contract | 26,72,88 | `packages/strategy-sdk`, `apps/api/app/domain/strategies` | contracts | none | none | Define initialize/validate/scan/entry/exit | none | contract tests | Strategies use SDK only | M | 108 |
| 109 | Strategy repository/service | 26,108 | `apps/api/app/domain/strategies` | repo, service | strategies use | none | Load/version/clone strategies | none | DB tests | Built-ins are immutable | M | 109 |
| 110 | Seed built-in strategies | 37,109 | seed folder | strategy seed | strategy rows | none | Seed 1% Breakout and EMA Pullback | none | seed tests | Built-ins are v1 immutable | M | 110 |
| 111 | Strategy APIs | 109 | interfaces/http | strategy router | none | `/api/v1/strategies` | List/detail/clone/export | strategy page later | API tests | Built-ins cannot be edited | M | 111 |
| 112 | Rule evaluation engine | 108-111 | domain/strategies | rule evaluator | rules use | none | Evaluate structured rules | none | unit tests | Rule output is deterministic | L | 112 |
| 113 | Quality filter contract | 97,112 | domain/quality | quality contracts | none | none | Define common quality checks | none | unit tests | Quality filter is shared | M | 113 |
| 114 | Liquidity quality filter | 113 | domain/quality | liquidity filter | none | none | Liquidity/turnover checks | none | unit tests | Low-quality candidates rejected | M | 114 |
| 115 | Spread/ATR quality filter | 78,113 | domain/quality | spread atr filters | none | none | Spread/ATR checks | none | unit tests | Risky candles rejected | M | 115 |
| 116 | Circuit/penny/huge candle filter | 113 | domain/quality | safety filters | none | none | Circuit/penny/huge candle checks | none | unit tests | Unsafe symbols are rejected | M | 116 |
| 117 | 1% Breakout rule engine | 74,95,112-116 | strategies/breakout1 | strategy implementation | none | none | Implement locked rule pipeline | none | golden tests | Rules match Volume 5 exactly | XL | 117 |
| 118 | EMA Pullback rule engine | 74,112-116 | strategies/emapullback | strategy implementation | none | none | Implement locked pullback pipeline | none | golden tests | Rules match Volume 5 exactly | XL | 118 |
| 119 | Strategy versioning guard | 109,117,118 | domain/strategies | immutability guard | versions use | strategy APIs | Prevent system edits | admin UI later | API tests | Built-ins are clone-only | M | 119 |
| 120 | Strategy clone service | 109,119 | domain/strategies | clone service | cloned rows | clone API | Clone system strategies | UI clone action later | API tests | Cloned strategies are editable copies | M | 120 |
| 121 | Strategy scanner integration | 100,117,118 | domain/scanner | strategy runner | scanner results | none | Run enabled strategies after filters | none | integration tests | Scanner emits strategy candidates | L | 121 |
| 122 | Signal candidate model | 27,121 | domain/signals | candidate schema | none | none | Normalize candidate signal | none | unit tests | Signal candidates include rule trace | M | 122 |
| 123 | Signal generation service | 27,122 | domain/signals | service, repo | signals/logs use | none | Persist generated/rejected signals | none | DB tests | Signals are auditable | M | 123 |
| 124 | Signal APIs | 123 | interfaces/http | signal router | none | `/api/v1/signals` | List/detail signals | signal page later | API tests | Signals can be queried | M | 124 |
| 125 | Strategy frontend list | 111 | apps/web/app/strategies | page/cards | none | consume strategy APIs | none | strategy cards | UI smoke | Built-ins visible with version/status | M | 125 |
| 126 | Strategy detail screens | 111,117,118 | same | detail pages | none | consume detail API | none | Breakout/Pullback screens | UI smoke | Each built-in has management screen | M | 126 |
| 127 | Signal frontend page | 124 | apps/web/app/signals | page/cards | none | consume signal APIs | none | signal cards | UI smoke | Signals visible with status/confidence stub | M | 127 |
| 128 | Strategy golden datasets | 117,118 | tests/fixtures | strategy fixtures | none | none | Known candle sessions | none | golden tests | Strategy behavior reproducible | L | 128 |
| 129 | Strategy milestone certification | 108-128 | tests/docs | certification report | none | none | Validate locked strategies | UI review | regression | Strategy engine approved | XL | 129 |

## Milestone 8: Risk, Capital, Signal Lifecycle, and Order Foundation

| Phase | Objective | Dependencies | Folders | Files to Create | Database Changes | APIs | Backend Tasks | Frontend Tasks | Tests | Acceptance Criteria | Complexity | Order |
| ---: | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---: |
| 130 | Risk SDK contract | 31,123 | packages/risk-sdk | risk contracts | none | none | Define risk validation interface | none | contract tests | Orders cannot bypass risk contract | M | 130 |
| 131 | Risk profile service | 31,130 | domain/risk | repo, service | risk_profiles use | risk APIs | CRUD tenant/user risk profiles | settings UI later | API tests | Defaults are 2 trades, 5x, 50/50 | M | 131 |
| 132 | Capital allocation engine | 130,131 | domain/risk | capital engine | none | none | 50/50 configurable split | none | unit tests | Quantity uses configured allocation | M | 132 |
| 133 | Leverage validation | 130,131 | domain/risk | leverage rule | none | none | 5x default configurable | none | unit tests | Leverage never hardcoded in orders | M | 133 |
| 134 | Max open positions rule | 130,131 | domain/risk | max position rule | positions read | none | Enforce max positions | none | unit tests | More than 2 defaults blocked | M | 134 |
| 135 | Duplicate trade rule | 42,130 | domain/risk | duplicate rule | signals/orders read | none | Block duplicate symbol/strategy | none | unit tests | Duplicate live orders prevented | L | 135 |
| 136 | Daily loss/profit rule | 130,131 | domain/risk | daily limits | trades read | none | Stop trading after limits | none | unit tests | Daily limits enforced | M | 136 |
| 137 | Exposure rule | 130,131 | domain/risk | exposure rule | positions read | none | Check capital exposure | none | unit tests | Exposure is configurable | M | 137 |
| 138 | Risk event persistence | 31,130-137 | domain/risk | risk event repo | risk_events use | none | Log pass/fail events | none | DB tests | Every rejection has reason | M | 138 |
| 139 | Risk APIs | 131-138 | interfaces/http | risk router | none | `/api/v1/risk` | Read/update risk profiles | settings UI later | API tests | Risk config can be managed | M | 139 |
| 140 | Signal lifecycle service | 123,138 | domain/signals | lifecycle service | signal status use | signal APIs | Pending/validated/rejected states | signal UI later | unit tests | Signal states are deterministic | M | 140 |
| 141 | Signal risk integration | 138,140 | domain/signals | risk integration | risk logs | none | Validate candidate before execution | none | integration tests | Signals cannot skip risk | L | 141 |
| 142 | Order SDK contract | 4,28,141 | domain/orders | order contracts | none | none | Define order request lifecycle | none | contract tests | Paper/live order paths share contract | M | 142 |
| 143 | Order repository/service | 28,142 | domain/orders | repo, service | orders/events use | none | Create/validate/order events | none | DB tests | Orders are evented and auditable | M | 143 |
| 144 | Quantity engine | 23,132,133 | domain/orders | quantity service | none | none | Calculate quantity with lot rules | none | unit tests | Broker validation precedes order | M | 144 |
| 145 | Order APIs | 143 | interfaces/http | order router | none | `/api/v1/orders` | List/detail/cancel shell | orders page later | API tests | Orders can be inspected | M | 145 |
| 146 | Position repository/service | 29,143 | domain/positions | repo, service | positions use | none | Open/update/close positions | none | DB tests | Positions link to orders/signals | M | 146 |
| 147 | Trade ledger service | 29,146 | domain/trades | ledger service | ledger use | none | Append immutable trade events | none | DB tests | Trade ledger is append-only | L | 147 |
| 148 | Position/trade APIs | 146,147 | interfaces/http | position/trade routers | none | `/positions`, `/trades` | Read position/trade state | UI later | API tests | Positions/trades queryable | M | 148 |
| 149 | Risk frontend settings shell | 139 | apps/web/app/settings/risk | risk settings page | none | consume risk APIs | none | risk form shell | UI smoke | Risk defaults visible/editable shell | M | 149 |
| 150 | Orders frontend shell | 145 | apps/web/app/orders | orders page/table | none | consume order APIs | none | orders table shell | UI smoke | Orders navigation exists | M | 150 |
| 151 | Positions frontend shell | 148 | apps/web/app/positions | positions page/table | none | consume positions APIs | none | positions table shell | UI smoke | Positions navigation exists | M | 151 |
| 152 | Risk/order milestone certification | 130-151 | tests/docs | certification report | none | none | Validate lifecycle and risk gates | UI review | regression | Risk/order foundation approved | L | 152 |

## Milestone 9: Paper Trading Engine

| Phase | Objective | Dependencies | Folders | Files to Create | Database Changes | APIs | Backend Tasks | Frontend Tasks | Tests | Acceptance Criteria | Complexity | Order |
| ---: | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---: |
| 153 | Paper wallet service | 30,132 | domain/paper | wallet repo/service | paper_wallet use | none | Create/update virtual wallet | none | DB tests | Default INR 100000 wallet exists | M | 153 |
| 154 | Paper order service | 30,142,153 | domain/paper | order service | paper_orders use | none | Simulate market order | none | unit tests | Paper orders use same signal/risk flow | M | 154 |
| 155 | Paper position service | 30,146,154 | domain/paper | position service | paper_positions use | none | Open/update paper positions | none | unit tests | Paper positions track PnL | M | 155 |
| 156 | Paper execution router | 141,154 | domain/execution | paper executor | paper rows | none | Route paper mode to paper engine | none | integration tests | Paper mode never needs broker | L | 156 |
| 157 | Paper PnL engine | 155 | domain/paper | pnl service | paper trades use | none | Calculate realized/unrealized PnL | none | unit tests | PnL is deterministic | M | 157 |
| 158 | Paper exit engine | 155,157 | domain/paper | exit service | paper trades use | none | SL/target/manual exit | none | unit tests | Paper exits follow same lifecycle | L | 158 |
| 159 | Paper reports service | 157,158 | domain/reports | paper reports | reports read models | none | Daily/weekly paper reports | none | unit tests | Paper reports derive from trades | M | 159 |
| 160 | Paper APIs | 153-159 | interfaces/http | paper router | none | `/api/v1/paper/*` | Wallet/orders/positions/PnL | paper UI later | API tests | Paper trading endpoints complete | M | 160 |
| 161 | Paper trading dashboard | 160 | apps/web/app/paper | paper page/widgets | none | consume paper APIs | none | wallet/PnL/orders UI | UI smoke | Paper mode is visually separated | M | 161 |
| 162 | Paper signal execution flow | 124,156,160 | signal/order integration | flow tests | paper rows | signal action API | Execute signal in paper mode | signal action UI later | integration tests | Valid signal can create paper trade | L | 162 |
| 163 | Paper analytics widgets | 159-161 | apps/web/app/paper | analytics widgets | none | consume reports | none | equity/PnL widgets | UI smoke | Paper analytics visible | M | 163 |
| 164 | Paper golden replay tests | 128,158 | tests/fixtures | paper fixtures | none | none | Validate known paper trades | none | golden tests | Paper results reproducible | L | 164 |
| 165 | Paper milestone certification | 153-164 | tests/docs | certification report | none | none | Validate full paper workflow | UI review | regression | Paper trading approved | L | 165 |

## Milestone 10: Real Trading Engine with Dhan Execution

| Phase | Objective | Dependencies | Folders | Files to Create | Database Changes | APIs | Backend Tasks | Frontend Tasks | Tests | Acceptance Criteria | Complexity | Order |
| ---: | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---: |
| 166 | Broker account persistence | 7,8,18 | domain/broker | repo/service | broker_accounts/tokens use | broker account APIs | Store encrypted credentials boundary | admin UI later | security tests | Broker secrets never plaintext | L | 166 |
| 167 | Dhan auth/session shell | 5,166 | plugins/dhan | session service | broker logs | none | Login/health placeholder | none | adapter tests | Dhan session is isolated to adapter | M | 167 |
| 168 | Dhan market order adapter | 5,142,167 | plugins/dhan | order adapter | none | none | Place order contract shell | none | contract tests | Adapter maps normalized market order | L | 168 |
| 169 | Broker circuit breaker | 50,167,168 | domain/broker | circuit breaker | broker_status/logs | none | Stop live orders on broker failure | alert UI later | unit tests | Broker failures fail closed | L | 169 |
| 170 | Real execution service | 141,143,168,169 | domain/execution | real executor | orders/events | none | Route live signal to broker | none | integration tests | Live execution only after validations | XL | 170 |
| 171 | SL/target order manager | 143,146,170 | domain/execution | sl target manager | order events | none | Manage SL/target lifecycle | none | unit tests | SL/targets are tracked | L | 171 |
| 172 | Trailing stop manager | 171 | domain/execution | trailing service | order events | none | Trail after target 1 | none | unit tests | Trailing respects config | L | 172 |
| 173 | Auto square-off service | 68,170 | domain/execution | square-off service | order events | none | Square off at 15:15 default | none | unit tests | Auto square-off is configurable | L | 173 |
| 174 | Emergency stop service | 169,170 | domain/execution | emergency service | audit logs | emergency API | Pause scanner/auto trading | dashboard button later | integration tests | Emergency stop blocks live orders | L | 174 |
| 175 | Recovery mode service | 45,147,170 | domain/recovery | recovery service | audit logs | recovery status API | Reconcile broker/orders/positions | status UI later | recovery tests | Restart creates no duplicates | XL | 175 |
| 176 | Real trading APIs | 170-175 | interfaces/http | live router | none | `/api/v1/live/*` | Live status/execute/square-off | live UI later | API tests | Live endpoints require validations | L | 176 |
| 177 | Live trading dashboard | 176 | apps/web/app/live | live page/widgets | none | consume live APIs | none | capital/broker/status UI | UI smoke | Live mode is visually distinct | M | 177 |
| 178 | Broker settings UI | 166,176 | apps/web/app/settings/broker | broker form | none | broker APIs | none | connect/status shell | UI smoke | Broker config is separated from strategy | M | 178 |
| 179 | Live sandbox certification suite | 168-176 | tests/broker | broker tests | none | none | Simulated broker flows | none | certification tests | Dhan adapter passes sandbox contract | L | 179 |
| 180 | Real trading milestone certification | 166-179 | tests/docs | certification report | none | none | Validate live safety gates | UI review | regression | Real trading approved for controlled release | XL | 180 |

## Milestone 11: Frontend Trading Workspace

| Phase | Objective | Dependencies | Folders | Files to Create | Database Changes | APIs | Backend Tasks | Frontend Tasks | Tests | Acceptance Criteria | Complexity | Order |
| ---: | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---: |
| 181 | App navigation shell | 69,103,125,150,151,161,177 | apps/web | layout/nav components | none | consume existing | none | sidebar/topbar/statusbar | UI smoke | Core modules are navigable | M | 181 |
| 182 | Design token foundation | 10 docs | apps/web/styles | token files | none | none | none | dark/light token map | visual tests | No hardcoded screen colors beyond tokens | M | 182 |
| 183 | Component library base | 182 | apps/web/components/ui | buttons, inputs, tables | none | none | none | reusable UI components | component tests | Screens use shared components | L | 183 |
| 184 | Dashboard page | 52,124,148,160,176,183 | apps/web/app/dashboard | dashboard widgets | none | multiple APIs | none | market/PnL/risk/status widgets | UI tests | Dashboard shows core status | L | 184 |
| 185 | Chart integration shell | 85,124,183 | apps/web/app/charts | chart page | none | indicator/signal APIs | none | chart + marker placeholders | UI tests | Chart screen ready for data | L | 185 |
| 186 | Orders/positions polish | 145,148,183 | apps/web/app/orders,positions | tables/filters | none | order/position APIs | none | filterable tables | UI tests | Orders/positions are scan-friendly | M | 186 |
| 187 | Reports frontend shell | 159,183 | apps/web/app/reports | report pages | none | reports APIs later | none | daily/monthly report shell | UI smoke | Reports navigation exists | M | 187 |
| 188 | Analytics frontend shell | 159,163,183 | apps/web/app/analytics | analytics pages | none | analytics APIs later | none | charts/widgets shell | UI smoke | Analytics shell exists | M | 188 |
| 189 | Notifications frontend shell | 32,183 | apps/web/app/notifications | notification page | none | notification APIs later | none | notification center shell | UI smoke | Notifications are visible | M | 189 |
| 190 | Settings frontend shell | 20,21,139,178,183 | apps/web/app/settings | settings pages | none | settings APIs | none | general/risk/broker/theme | UI tests | Settings grouped by domain | L | 190 |
| 191 | Admin tenant management | 17,21,183 | apps/admin/app/tenants | admin tenant pages | none | tenant APIs | none | tenant CRUD shell | UI tests | Admin can manage tenants | L | 191 |
| 192 | Admin operations dashboard | 52,55,183 | apps/admin/app/operations | ops dashboard | none | health APIs | none | service health UI | UI tests | Ops can see platform health | L | 192 |
| 193 | Accessibility pass | 181-192 | apps/web,apps/admin | a11y notes/fixes | none | none | none | keyboard/labels/focus | a11y tests | WCAG-ready baseline | M | 193 |
| 194 | Responsive pass | 181-193 | apps/web,apps/admin | responsive fixes | none | none | none | mobile/tablet layouts | visual tests | UI scales desktop to mobile | M | 194 |
| 195 | Frontend milestone certification | 181-194 | tests/docs | UI certification report | none | none | none | review all screens | E2E smoke | Frontend workspace approved | L | 195 |

## Milestone 12: Backtesting, Replay, Reports, Analytics, AI

| Phase | Objective | Dependencies | Folders | Files to Create | Database Changes | APIs | Backend Tasks | Frontend Tasks | Tests | Acceptance Criteria | Complexity | Order |
| ---: | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---: |
| 196 | Backtest engine contract | 73,108,147 | domain/backtesting | contracts | backtest tables optional | none | Define reusable strategy replay | none | contract tests | Same strategy code is reused | L | 196 |
| 197 | Backtest runner | 196 | domain/backtesting | runner | backtest results | backtest APIs | Run strategies on historical candles | backtest UI later | integration tests | Backtests produce PnL/drawdown | XL | 197 |
| 198 | Replay engine contract | 100,196 | domain/replay | contracts | replay sessions | none | Define candle replay pipeline | none | contract tests | Replay can simulate market day | L | 198 |
| 199 | Replay runner | 198 | domain/replay | runner | replay results | replay APIs | Replay scanner/strategy/orders | replay UI later | golden tests | Certified days replay consistently | XL | 199 |
| 200 | Reports service | 147,159,197 | domain/reports | reports service | read models | `/api/v1/reports` | Daily/monthly/strategy reports | reports UI wire | API tests | Reports derive from ledger/trades | L | 200 |
| 201 | Analytics service | 147,197,200 | domain/analytics | analytics service | read models | `/api/v1/analytics` | Equity/drawdown/heatmap metrics | analytics UI wire | API tests | Analytics query without write impact | L | 201 |
| 202 | AI confidence engine | 33,123,141 | domain/ai | confidence service | ai_confidence use | AI APIs | Score signals 0-100 | AI widget later | unit tests | Every signal can receive explanation | L | 202 |
| 203 | Market regime engine | 33,65,202 | domain/ai | regime service | ai_regime use | regime API | Classify market regime | regime widget later | unit tests | Regime is advisory/configurable | L | 203 |
| 204 | AI journal service | 33,147,202 | domain/ai | journal service | ai_journal use | journal API | Generate trade journal entries | journal UI later | unit tests | Closed trades produce journal entries | M | 204 |
| 205 | AI recommendations | 33,202-204 | domain/ai | recommendation service | ai_recommendations use | recommendations API | Advisory recommendations only | AI panel later | unit tests | AI never places trades | L | 205 |
| 206 | Strategy benchmarking | 197,202 | domain/ai | benchmark service | benchmark rows | benchmark API | Compare built-in/cloned strategies | benchmark UI later | integration tests | Production rules remain immutable | L | 206 |
| 207 | Experiment framework | 197,206 | domain/experiments | experiment service | experiments | experiment API | Paper-only A/B strategy tests | experiment UI later | integration tests | Experiments cannot affect live directly | L | 207 |
| 208 | AI analytics dashboard | 202-207,195 | apps/web/app/ai | AI pages/widgets | none | AI APIs | none | confidence/regime/recs UI | UI tests | AI is advisory and explainable | M | 208 |
| 209 | Backtest/replay frontend | 197-199,195 | apps/web/app/backtesting | pages | none | backtest/replay APIs | none | run/results UI | UI tests | Backtest/replay are usable | L | 209 |
| 210 | Analytics milestone certification | 196-209 | tests/docs | certification report | none | none | Validate backtest/replay/AI | UI review | regression | Intelligence/reporting approved | XL | 210 |

## Milestone 13: Security, QA, DevOps, and Production Release

| Phase | Objective | Dependencies | Folders | Files to Create | Database Changes | APIs | Backend Tasks | Frontend Tasks | Tests | Acceptance Criteria | Complexity | Order |
| ---: | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---: |
| 211 | Security hardening pass | 180,210 | all | security checklist fixes | maybe indexes | all | Validate auth/RBAC/secrets/rate limits | security UI fixes | security tests | No critical security gaps | XL | 211 |
| 212 | RBAC permission expansion | 18,21,211 | domain/auth | permissions service | permissions use | admin permission APIs | Fine-grained roles | admin UI | API tests | Admin/trader/viewer separated | L | 212 |
| 213 | Rate limiting | 43,211 | interfaces/http | rate middleware | none | all | Tenant/user/IP rate limits | error handling | API tests | Abuse is throttled | M | 213 |
| 214 | Secret rotation plan | 8,166,211 | docs/security | rotation runbook | none | none | Define token rotation process | admin status later | security review | Secrets have rotation procedure | M | 214 |
| 215 | Observability integration | 52,53,192 | apps/api,worker,scheduler | metrics/tracing config | none | health/metrics | Metrics, traces, structured logs | ops dashboard | observability tests | Requests are traceable end-to-end | L | 215 |
| 216 | Load testing suite | 107,180,195,210 | tests/load | load scripts | none | all critical | Simulate tenants/users/orders | none | load tests | Graceful degradation verified | L | 216 |
| 217 | Chaos/recovery suite | 175,215 | tests/chaos | chaos scripts | none | recovery APIs | Redis/db/broker failure drills | ops UI | chaos tests | System enters safe mode | XL | 217 |
| 218 | Golden dataset certification | 128,164,199 | tests/golden | certified datasets | none | none | Certified strategy/replay outputs | none | golden tests | Releases reproduce expected trades | L | 218 |
| 219 | CI/CD production pipeline | 16,195,211 | `.github`, `docker` | deploy workflows | migrations | health checks | Build/test/deploy/rollback | none | pipeline tests | Failed checks block deploy | L | 219 |
| 220 | Vercel production config | 195,219 | deployment configs | vercel project docs | none | frontend | Configure frontend deployment | frontend env | smoke tests | Frontend deploys reproducibly | M | 220 |
| 221 | Railway production config | 180,219 | deployment configs | railway env docs | none | backend | Configure backend deployment | none | smoke tests | Backend deploys with health checks | M | 221 |
| 222 | Supabase production config | 38,219 | deployment docs | Supabase runbook | production DB | none | DB backups, migrations, RLS plan | none | restore tests | DB deployment is rollback-ready | L | 222 |
| 223 | Upstash production config | 45,219 | deployment docs | Upstash runbook | none | none | Redis queues/locks/env setup | none | integration tests | Redis dependency is production-ready | M | 223 |
| 224 | Production operations runbooks | 215-223 | docs/runbooks | final runbooks | none | none | Market open/close/recovery | ops UI reference | tabletop tests | Ops can run production day | M | 224 |
| 225 | Release candidate freeze | 211-224 | docs/releases | RC checklist | migrations frozen | all | Freeze scope and run full suite | final UI pass | full regression | RC is deployable | M | 225 |
| 226 | UAT paper trading | 225 | staging | UAT report | staging data | all paper | Validate paper workflows | user review | UAT tests | Paper trading accepted | L | 226 |
| 227 | UAT controlled live trading | 226 | staging/prod pilot | live UAT report | pilot data | live APIs | Controlled Dhan execution validation | user review | live certification | Live trading accepted with safeguards | XL | 227 |
| 228 | Compliance/legal review | 227 | docs/compliance | compliance packet | none | none | Prepare evidence and disclaimers | legal copy | review | Production has compliance sign-off | L | 228 |
| 229 | Production release | 225-228 | deployment | release notes | production migration | all | Deploy v1.0 stable | monitor launch | smoke/regression | Production v1.0 is live | XL | 229 |
| 230 | Post-release monitoring | 229 | ops | launch report | production observations | health | Monitor metrics/incidents | ops dashboards | smoke tests | No P1/P2 unresolved launch issues | M | 230 |
| 231 | Postmortem and backlog reset | 230 | docs/governance | retrospective | none | none | Record lessons and v1.1 backlog | none | review | Next roadmap is evidence-based | S | 231 |

## Dependency Graph

```mermaid
flowchart TD
  P0["Phase 0 Repository Bootstrap"] --> P1["Phase 1 Authentication"]
  P1 --> P2["Phase 2 White Label Foundation"]
  P2 --> P3["Phase 3 Market Data SDK"]

  P3 --> M1["Milestone 1: Broker SDK and Provider Foundation (4-15)"]
  M1 --> M2["Milestone 2: Database Foundation (16-38)"]
  M2 --> M3["Milestone 3: Events, Audit, Reliability (39-55)"]
  M2 --> M4["Milestone 4: Watchlists, Symbols, Calendar (56-71)"]
  M3 --> M4

  M4 --> M5["Milestone 5: Indicator Engine (72-87)"]
  M5 --> M6["Milestone 6: Scanner Engine (88-107)"]
  M6 --> M7["Milestone 7: Strategy Engine (108-129)"]
  M7 --> M8["Milestone 8: Risk, Signal, Order Foundation (130-152)"]
  M8 --> M9["Milestone 9: Paper Trading Engine (153-165)"]
  M8 --> M10["Milestone 10: Real Trading with Dhan (166-180)"]

  M9 --> M11["Milestone 11: Frontend Trading Workspace (181-195)"]
  M10 --> M11
  M7 --> M12["Milestone 12: Backtesting, Replay, Reports, AI (196-210)"]
  M9 --> M12
  M10 --> M12

  M11 --> M13["Milestone 13: Security, QA, DevOps, Production (211-231)"]
  M12 --> M13
  M13 --> PROD["Production Release"]
```

## Critical Path

```text
0 -> 1 -> 2 -> 3 -> 4-15 -> 16-38 -> 39-55 -> 56-71 -> 72-87
-> 88-107 -> 108-129 -> 130-152 -> 153-165 -> 166-180
-> 181-195 -> 196-210 -> 211-231 -> Production Release
```

## Parallelization Notes

- Frontend shell work can begin once the corresponding APIs are contract-stable.
- Paper trading and controlled real trading share risk/order/signal foundations but should be certified separately.
- Backtesting and replay should wait until built-in strategies are locked and golden datasets exist.
- AI remains advisory and should not block paper trading or real trading release readiness.
- Production deployment should not begin until security, QA, runbooks, and rollback processes are complete.

