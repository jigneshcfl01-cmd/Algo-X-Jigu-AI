from datetime import UTC, datetime, timedelta

import pytest

from apps.api.app.domain.indicators.ema import EmaEngine
from apps.api.app.domain.market_data.contracts import Candle


def make_candles(closes: list[float]) -> list[Candle]:
    base_time = datetime(2026, 1, 1, 9, 15, tzinfo=UTC)
    return [
        Candle(
            symbol="RELIANCE",
            timeframe="5m",
            open=close,
            high=close + 1,
            low=close - 1,
            close=close,
            volume=1000,
            timestamp=base_time + timedelta(minutes=5 * index),
        )
        for index, close in enumerate(closes)
    ]


def test_ema_calculation_matches_reference_values() -> None:
    engine = EmaEngine()
    candles = make_candles([10, 11, 12, 13, 14, 15])

    points = engine.calculate(candles, period=3)

    assert [point.value for point in points[:2]] == [None, None]
    assert points[2].value == pytest.approx(11.0)
    assert points[3].value == pytest.approx(12.0)
    assert points[4].value == pytest.approx(13.0)
    assert points[5].value == pytest.approx(14.0)


def test_latest_ema_returns_final_point() -> None:
    engine = EmaEngine()
    candles = make_candles([100, 102, 104, 108, 110])

    latest = engine.latest(candles, period=3)

    assert latest.symbol == "RELIANCE"
    assert latest.timeframe == "5m"
    assert latest.period == 3
    assert latest.value == pytest.approx(107.5)


def test_ema_rising_detects_recent_rise() -> None:
    engine = EmaEngine()
    candles = make_candles([10, 11, 12, 14, 16, 18])

    assert engine.is_rising(candles, period=3, lookback=3) is True


def test_ema_rejects_invalid_period() -> None:
    engine = EmaEngine()

    with pytest.raises(ValueError, match="period"):
        engine.calculate(make_candles([10, 11, 12]), period=0)


def test_ema_rejects_insufficient_candles() -> None:
    engine = EmaEngine()

    with pytest.raises(ValueError, match="Candle count"):
        engine.calculate(make_candles([10, 11]), period=3)
