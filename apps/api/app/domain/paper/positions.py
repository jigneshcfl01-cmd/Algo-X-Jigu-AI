from dataclasses import dataclass, replace
from datetime import UTC, datetime
from enum import StrEnum

from apps.api.app.domain.broker.contracts import ProductType


class PaperPositionStatus(StrEnum):
    OPEN = "OPEN"
    CLOSED = "CLOSED"


class PaperExitReason(StrEnum):
    STOP_LOSS = "STOP_LOSS"
    TARGET_1 = "TARGET_1"
    TARGET_2 = "TARGET_2"
    MANUAL = "MANUAL"
    AUTO_SQUARE_OFF = "AUTO_SQUARE_OFF"
    EMERGENCY_STOP = "EMERGENCY_STOP"


@dataclass(frozen=True)
class PaperPosition:
    id: str
    paper_order_id: str
    symbol: str
    exchange: str
    quantity: int
    entry_price: float
    current_price: float
    stop_loss: float
    target1: float
    target2: float
    product_type: ProductType
    status: PaperPositionStatus
    unrealized_pnl: float
    realized_pnl: float
    opened_at: datetime
    updated_at: datetime
    closed_at: datetime | None = None
    exit_price: float | None = None
    exit_reason: PaperExitReason | None = None


@dataclass(frozen=True)
class PaperPositionCloseResult:
    position: PaperPosition
    realized_pnl: float
    exit_reason: PaperExitReason


class PaperPositionManager:
    def open_position(
        self,
        *,
        position_id: str,
        paper_order_id: str,
        symbol: str,
        exchange: str,
        quantity: int,
        entry_price: float,
        stop_loss: float,
        target1: float,
        target2: float,
        opened_at: datetime | None = None,
    ) -> PaperPosition:
        self._validate_open_position(
            quantity=quantity,
            entry_price=entry_price,
            stop_loss=stop_loss,
            target1=target1,
            target2=target2,
        )
        now = opened_at or datetime.now(UTC)
        return PaperPosition(
            id=position_id,
            paper_order_id=paper_order_id,
            symbol=symbol,
            exchange=exchange,
            quantity=quantity,
            entry_price=entry_price,
            current_price=entry_price,
            stop_loss=stop_loss,
            target1=target1,
            target2=target2,
            product_type=ProductType.INTRADAY,
            status=PaperPositionStatus.OPEN,
            unrealized_pnl=0.0,
            realized_pnl=0.0,
            opened_at=now,
            updated_at=now,
        )

    def mark_to_market(
        self,
        position: PaperPosition,
        *,
        current_price: float,
        updated_at: datetime | None = None,
    ) -> PaperPosition:
        self._require_open(position)
        if current_price <= 0:
            raise ValueError("Current price must be greater than zero.")

        unrealized_pnl = self._calculate_pnl(
            entry_price=position.entry_price,
            exit_price=current_price,
            quantity=position.quantity,
        )
        return replace(
            position,
            current_price=current_price,
            unrealized_pnl=unrealized_pnl,
            updated_at=updated_at or datetime.now(UTC),
        )

    def evaluate_exit(self, position: PaperPosition) -> PaperExitReason | None:
        self._require_open(position)
        if position.current_price <= position.stop_loss:
            return PaperExitReason.STOP_LOSS
        if position.current_price >= position.target2:
            return PaperExitReason.TARGET_2
        if position.current_price >= position.target1:
            return PaperExitReason.TARGET_1
        return None

    def close_position(
        self,
        position: PaperPosition,
        *,
        exit_price: float,
        exit_reason: PaperExitReason,
        closed_at: datetime | None = None,
    ) -> PaperPositionCloseResult:
        self._require_open(position)
        if exit_price <= 0:
            raise ValueError("Exit price must be greater than zero.")

        realized_pnl = self._calculate_pnl(
            entry_price=position.entry_price,
            exit_price=exit_price,
            quantity=position.quantity,
        )
        now = closed_at or datetime.now(UTC)
        closed_position = replace(
            position,
            current_price=exit_price,
            status=PaperPositionStatus.CLOSED,
            unrealized_pnl=0.0,
            realized_pnl=realized_pnl,
            updated_at=now,
            closed_at=now,
            exit_price=exit_price,
            exit_reason=exit_reason,
        )
        return PaperPositionCloseResult(
            position=closed_position,
            realized_pnl=realized_pnl,
            exit_reason=exit_reason,
        )

    def _calculate_pnl(self, *, entry_price: float, exit_price: float, quantity: int) -> float:
        return round((exit_price - entry_price) * quantity, 2)

    def _validate_open_position(
        self,
        *,
        quantity: int,
        entry_price: float,
        stop_loss: float,
        target1: float,
        target2: float,
    ) -> None:
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")
        if entry_price <= 0:
            raise ValueError("Entry price must be greater than zero.")
        if stop_loss <= 0:
            raise ValueError("Stop loss must be greater than zero.")
        if stop_loss >= entry_price:
            raise ValueError("Stop loss must be below entry price for BUY paper positions.")
        if target1 <= entry_price:
            raise ValueError("Target 1 must be above entry price for BUY paper positions.")
        if target2 < target1:
            raise ValueError("Target 2 must be greater than or equal to Target 1.")

    def _require_open(self, position: PaperPosition) -> None:
        if position.status != PaperPositionStatus.OPEN:
            raise ValueError("Paper position is not open.")
