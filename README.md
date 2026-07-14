# AlgoX AI

Enterprise White Label AI Algorithmic Trading Platform.

AlgoX AI is designed as a production-grade, multi-tenant, white-label trading operating system with paper trading, live trading, configurable broker and market data adapters, immutable system strategies, AI decision support, and an extensible plugin ecosystem.

## Default Platform Configuration

| Area | Default |
| --- | --- |
| Market data | Angel One |
| Order execution | Dhan |
| Frontend deployment | Vercel |
| Backend deployment | Railway |
| Database | PostgreSQL via Supabase |
| Redis | Upstash |
| Backend framework | FastAPI |
| Frontend framework | Next.js |
| Backend language | Python |
| Frontend language | TypeScript |

## Trading Defaults

- Intraday only
- Market orders only
- 5x leverage, configurable
- Maximum open trades: 2
- Capital split: 50% and 50%, configurable
- Default watchlist: NIFTY 500
- Built-in strategies: 1% Breakout and EMA 9 / EMA 15 Pullback
- Built-in strategies are immutable and cloneable

## Repository Layout

```text
apps/          Product applications
packages/      Shared SDKs and reusable libraries
plugins/       Provider and extension plugins
strategies/    System and custom strategy packages
watchlists/    Versioned watchlist sources
docs/          Architecture and product documentation
tests/         Cross-application tests
docker/        Container and compose assets
scripts/       Developer and CI automation
configs/       Shared configuration templates
```

## Phase Status

Current phase: Phase 0 - Repository Bootstrap.

Coding for trading modules begins only after the relevant architecture and acceptance criteria are approved.

## Documentation

Start with [docs/README.md](./docs/README.md) for the complete AEDM documentation set.

