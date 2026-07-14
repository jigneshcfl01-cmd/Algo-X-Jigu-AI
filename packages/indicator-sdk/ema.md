# EMA Engine

Phase 7.3 implements the Exponential Moving Average engine.

## Formula

```text
multiplier = 2 / (period + 1)
seed EMA = SMA(first period closes)
EMA = ((close - previous EMA) * multiplier) + previous EMA
```

## Rules

- EMA uses normalized `Candle` inputs.
- The first `period - 1` outputs are `null`.
- The first available EMA value is seeded with SMA.
- EMA does not read market provider APIs directly.
- EMA does not know scanner, strategy, broker, risk, paper trading, or live trading.

## Supported Initial Periods

- EMA 9
- EMA 15

The engine supports any positive integer period.

