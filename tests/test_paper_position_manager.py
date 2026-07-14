from datetime import UTC, datetime

import pytest

from apps.api.app.domain.broker.contracts import ProductType
from apps.api.app.domain.paper.positions import (
    PaperExitReason,
    PaperPositionManager,
    PaperPositionStatus,
)


def test_open_position_creates_intraday_position() -> None:
    manager = PaperPositionManager()
    opened_at = datetime(2026, 1, 1, 9, 30, tzinfo=UTC)

    position = manager.open_position(
        position_id="position-1",
        paper_order_id="paper-order-1",
        symbol="RELIANCE",
        exchange="NSE",
        quantity=10,
        entry_price=100.0,
        stop_loss=95.0,
        target1=115.0,
        target2=120.0,
        opened_at=opened_at,
    )

    assert position.status == PaperPositionStatus.OPEN
    assert position.product_type == ProductType.INTRADAY
    assert position.current_price == 100.0
    assert position.unrealized_pnl == 0.0
    assert position.opened_at == opened_at


def test_mark_to_market_updates_unrealized_pnl() -> None:
    manager = PaperPositionManager()
    position = manager.open_position(
        position_id="position-1",
        paper_order_id="paper-order-1",
        symbol="RELIANCE",
        exchange="NSE",
        quantity=10,
        entry_price=100.0,
        stop_loss=95.0,
        target1=115.0,
        target2=120.0,
    )

    updated = manager.mark_to_market(position, current_price=108.25)

    assert updated.current_price == 108.25
    assert updated.unrealized_pnl == 82.5


def test_evaluate_exit_detects_stop_loss_and_targets() -> None:
    manager = PaperPositionManager()
    position = manager.open_position(
        position_id="position-1",
        paper_order_id="paper-order-1",
        symbol="RELIANCE",
        exchange="NSE",
        quantity=10,
        entry_price=100.0,
        stop_loss=95.0,
        target1=115.0,
        target2=120.0,
    )

    stopped = manager.mark_to_market(position, current_price=94.5)
    assert manager.evaluate_exit(stopped) == PaperExitReason.STOP_LOSS

    target1 = manager.mark_to_market(position, current_price=115.0)
    assert manager.evaluate_exit(target1) == PaperExitReason.TARGET_1

    target2 = manager.mark_to_market(position, current_price=121.0)
    assert manager.evaluate_exit(target2) == PaperExitReason.TARGET_2


def test_close_position_sets_realized_pnl_and_exit_reason() -> None:
    manager = PaperPositionManager()
    position = manager.open_position(
        position_id="position-1",
        paper_order_id="paper-order-1",
        symbol="RELIANCE",
        exchange="NSE",
        quantity=10,
        entry_price=100.0,
        stop_loss=95.0,
        target1=115.0,
        target2=120.0,
    )

    result = manager.close_position(
        position,
        exit_price=116.5,
        exit_reason=PaperExitReason.TARGET_1,
    )

    assert result.realized_pnl == 165.0
    assert result.exit_reason == PaperExitReason.TARGET_1
    assert result.position.status == PaperPositionStatus.CLOSED
    assert result.position.unrealized_pnl == 0.0
    assert result.position.realized_pnl == 165.0


def test_invalid_position_inputs_are_rejected() -> None:
    manager = PaperPositionManager()

    with pytest.raises(ValueError, match="Quantity"):
        manager.open_position(
            position_id="position-1",
            paper_order_id="paper-order-1",
            symbol="RELIANCE",
            exchange="NSE",
            quantity=0,
            entry_price=100.0,
            stop_loss=95.0,
            target1=115.0,
            target2=120.0,
        )

    with pytest.raises(ValueError, match="Stop loss"):
        manager.open_position(
            position_id="position-1",
            paper_order_id="paper-order-1",
            symbol="RELIANCE",
            exchange="NSE",
            quantity=1,
            entry_price=100.0,
            stop_loss=101.0,
            target1=115.0,
            target2=120.0,
        )


def test_closed_position_cannot_be_updated() -> None:
    manager = PaperPositionManager()
    position = manager.open_position(
        position_id="position-1",
        paper_order_id="paper-order-1",
        symbol="RELIANCE",
        exchange="NSE",
        quantity=10,
        entry_price=100.0,
        stop_loss=95.0,
        target1=115.0,
        target2=120.0,
    )
    closed = manager.close_position(
        position,
        exit_price=110.0,
        exit_reason=PaperExitReason.MANUAL,
    ).position

    with pytest.raises(ValueError, match="not open"):
        manager.mark_to_market(closed, current_price=111.0)
