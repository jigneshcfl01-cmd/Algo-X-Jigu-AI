import pytest

from apps.api.app.core.config import Settings
from apps.api.app.domain.broker.contracts import (
    BrokerCredentials,
    ModifyOrderRequest,
    OrderRequest,
    OrderSide,
    OrderStatus,
    OrderType,
    ProductType,
)
from apps.api.app.infrastructure.broker.dhan_adapter import DhanBrokerAdapter
from apps.api.app.infrastructure.broker.registry import BrokerRegistry


def test_broker_registry_resolves_dhan_as_default() -> None:
    registry = BrokerRegistry(
        Settings(
            ORDER_PROVIDER="dhan",
            JWT_SECRET="test-secret-with-at-least-32-bytes",  # noqa: S106
        )
    )

    assert registry.default_broker_name() == "dhan"
    assert registry.list_broker_names() == ["dhan"]
    assert isinstance(registry.get_broker(), DhanBrokerAdapter)


@pytest.mark.asyncio
async def test_dhan_adapter_shell_never_places_live_orders() -> None:
    adapter = DhanBrokerAdapter(
        Settings(
            ORDER_PROVIDER="dhan",
            JWT_SECRET="test-secret-with-at-least-32-bytes",  # noqa: S106
        )
    )

    health = await adapter.health()
    assert health.status == "ready"
    assert health.connected is False

    session = await adapter.login(BrokerCredentials(client_id="dhan-client", api_key="api-key"))
    assert session.broker == "dhan"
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
    buy_response = await adapter.buy(order)
    assert buy_response.status == OrderStatus.REJECTED
    assert "not implemented" in buy_response.message

    sell_order = OrderRequest(
        symbol="RELIANCE",
        exchange="NSE",
        side=OrderSide.SELL,
        quantity=1,
        order_type=OrderType.MARKET,
        product_type=ProductType.INTRADAY,
        correlation_id="correlation-2",
        idempotency_key="idem-2",
    )
    sell_response = await adapter.sell(sell_order)
    assert sell_response.status == OrderStatus.REJECTED

    modify_response = await adapter.modify(ModifyOrderRequest(broker_order_id="order-1"))
    assert modify_response.status == OrderStatus.REJECTED

    cancel_response = await adapter.cancel("order-1")
    assert cancel_response.status == OrderStatus.REJECTED

    assert await adapter.positions() == []
    assert await adapter.orders() == []

    funds = await adapter.funds()
    assert funds.available_cash == 0.0
    assert funds.used_margin == 0.0
    assert funds.available_margin == 0.0
