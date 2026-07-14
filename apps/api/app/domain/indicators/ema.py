from dataclasses import dataclass

from apps.api.app.domain.market_data.contracts import Candle


@dataclass(frozen=True)
class EmaPoint:
    symbol: str
    timeframe: str
    period: int
    value: float | None
    source_close: float


class EmaEngine:
    def calculate(self, candles: list[Candle], period: int) -> list[EmaPoint]:
        self._validate(candles, period)

        multiplier = 2 / (period + 1)
        ema_values: list[float | None] = []
        previous_ema: float | None = None

        for index, candle in enumerate(candles):
            if index < period - 1:
                ema_values.append(None)
                continue

            if index == period - 1:
                seed = sum(item.close for item in candles[:period]) / period
                previous_ema = seed
                ema_values.append(seed)
                continue

            if previous_ema is None:
                raise RuntimeError("EMA seed was not initialized.")

            current_ema = ((candle.close - previous_ema) * multiplier) + previous_ema
            previous_ema = current_ema
            ema_values.append(current_ema)

        return [
            EmaPoint(
                symbol=candle.symbol,
                timeframe=candle.timeframe,
                period=period,
                value=value,
                source_close=candle.close,
            )
            for candle, value in zip(candles, ema_values, strict=True)
        ]

    def latest(self, candles: list[Candle], period: int) -> EmaPoint:
        values = self.calculate(candles, period)
        return values[-1]

    def is_rising(self, candles: list[Candle], period: int, lookback: int = 2) -> bool:
        values = [
            point.value for point in self.calculate(candles, period) if point.value is not None
        ]
        if len(values) < lookback:
            return False
        recent = values[-lookback:]
        return all(
            current > previous for previous, current in zip(recent, recent[1:], strict=False)
        )

    def _validate(self, candles: list[Candle], period: int) -> None:
        if period <= 0:
            raise ValueError("EMA period must be greater than zero.")
        if not candles:
            raise ValueError("At least one candle is required.")
        if len(candles) < period:
            raise ValueError("Candle count must be greater than or equal to the EMA period.")
