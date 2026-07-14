from datetime import UTC, datetime

import pytest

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
    OrderSide,
    OrderStatus,
    OrderType,
    Position,
    ProductType,
)


class FakeBroker(Broker):
    name = "fake"

    async def login(self, credentials: BrokerCredentials) -> BrokerSession:
        return BrokerSession(
            broker=self.name,
            client_id=credentials.client_id,
            connected=True,
        )

    async def buy(self, order: OrderRequest) -> OrderResponse:
        assert order.side == OrderSide.BUY
        return OrderResponse(
            broker=self.name,
            broker_order_id="fake-buy-1",
            status=OrderStatus.PLACED,
            message="Buy order accepted",
        )

    async def sell(self, order: OrderRequest) -> OrderResponse:
        assert order.side == OrderSide.SELL
        return OrderResponse(
            broker=self.name,
            broker_order_id="fake-sell-1",
            status=OrderStatus.PLACED,
            message="Sell order accepted",
        )

    async def modify(self, order: ModifyOrderRequest) -> OrderResponse:
        return OrderResponse(
            broker=self.name,
            broker_order_id=order.broker_order_id,
            status=OrderStatus.ACCEPTED,
            message="Modify accepted",
        )

    async def cancel(self, broker_order_id: str) -> OrderResponse:
        return OrderResponse(
            broker=self.name,
            broker_order_id=broker_order_id,
            status=OrderStatus.CANCELLED,
            message="Order cancelled",
        )

    async def positions(self) -> list[Position]:
        return [
            Position(
                symbol="RELIANCE",
                exchange="NSE",
                quantity=1,
                average_price=2500.0,
                current_price=2510.0,
                pnl=10.0,
                product_type=ProductType.INTRADAY,
            )
        ]

    async def orders(self) -> list[BrokerOrder]:
        return [
            BrokerOrder(
                broker_order_id="fake-buy-1",
                symbol="RELIANCE",
                side=OrderSide.BUY,
                quantity=1,
                status=OrderStatus.PLACED,
                created_at=datetime.now(UTC),
            )
        ]

    async def funds(self) -> Funds:
        return Funds(
            available_cash=100000.0,
            used_margin=0.0,
            available_margin=100000.0,
        )

    async def health(self) -> BrokerHealth:
        return BrokerHealth(
            broker=self.name,
            status="ready",
            connected=False,
            message="Fake broker is ready",
        )


@pytest.mark.asyncio
async def test_broker_contract_supports_normalized_order_lifecycle() -> None:
    broker = FakeBroker()

    session = await broker.login(BrokerCredentials(client_id="client-1", api_key="test-api-key"))
    assert session.connected is True

    order = OrderRequest(
        symbol="RELIANCE",
        exchange="NSE",
        side=OrderSide.BUY,
        quantity=1,
        order_type=OrderType.MARKET,
        product_type=ProductType.INTRADAY,
        correlation_id="correlation-1",
        idempotency_key="idem-1",
    )
    response = await broker.buy(order)
    assert response.status == OrderStatus.PLACED
    assert response.broker_order_id == "fake-buy-1"

    modify_response = await broker.modify(
        ModifyOrderRequest(broker_order_id=response.broker_order_id, quantity=1)
    )
    assert modify_response.status == OrderStatus.ACCEPTED

    positions = await broker.positions()
    assert positions[0].product_type == ProductType.INTRADAY

    orders = await broker.orders()
    assert orders[0].side == OrderSide.BUY

    funds = await broker.funds()
    assert funds.available_margin == 100000.0

    health = await broker.health()
    assert health.broker == "fake"
