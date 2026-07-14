from apps.api.app.core.config import Settings
from apps.api.app.domain.broker.contracts import (
    Broker,
    BrokerCredentials,
    BrokerHealth,
    BrokerOrder,
    BrokerSession,
    Funds,
    ModifyOrderRequest,
    OrderRequest,
    OrderResponse,
    OrderStatus,
    Position,
)


class DhanBrokerAdapter(Broker):
    name = "dhan"

    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self._connected = False
        self._client_id: str | None = None

    async def login(self, credentials: BrokerCredentials) -> BrokerSession:
        self._connected = True
        self._client_id = credentials.client_id
        return BrokerSession(
            broker=self.name,
            client_id=credentials.client_id,
            connected=True,
        )

    async def disconnect(self) -> BrokerHealth:
        self._connected = False
        self._client_id = None
        return BrokerHealth(
            broker=self.name,
            status="disconnected",
            connected=False,
            message="Dhan broker adapter shell disconnected.",
        )

    async def buy(self, order: OrderRequest) -> OrderResponse:
        return self._not_implemented_order_response(
            broker_order_id=f"phase-4-2-buy-{order.idempotency_key}",
        )

    async def sell(self, order: OrderRequest) -> OrderResponse:
        return self._not_implemented_order_response(
            broker_order_id=f"phase-4-2-sell-{order.idempotency_key}",
        )

    async def modify(self, order: ModifyOrderRequest) -> OrderResponse:
        return self._not_implemented_order_response(broker_order_id=order.broker_order_id)

    async def cancel(self, broker_order_id: str) -> OrderResponse:
        return self._not_implemented_order_response(broker_order_id=broker_order_id)

    async def positions(self) -> list[Position]:
        return []

    async def orders(self) -> list[BrokerOrder]:
        return []

    async def funds(self) -> Funds:
        return Funds(
            available_cash=0.0,
            used_margin=0.0,
            available_margin=0.0,
        )

    async def health(self) -> BrokerHealth:
        message = (
            "Dhan broker adapter shell is available. "
            "Live credentials and order placement are not configured in Phase 4.2."
        )
        return BrokerHealth(
            broker=self.name,
            status="connected" if self._connected else "ready",
            connected=self._connected,
            message=message,
        )

    def _not_implemented_order_response(self, broker_order_id: str) -> OrderResponse:
        return OrderResponse(
            broker=self.name,
            broker_order_id=broker_order_id,
            status=OrderStatus.REJECTED,
            message="Live Dhan order placement is not implemented in Phase 4.2.",
        )
