from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum


class OrderSide(StrEnum):
    BUY = "BUY"
    SELL = "SELL"


class OrderType(StrEnum):
    MARKET = "MARKET"


class ProductType(StrEnum):
    INTRADAY = "INTRADAY"


class OrderStatus(StrEnum):
    CREATED = "CREATED"
    VALIDATED = "VALIDATED"
    PLACED = "PLACED"
    ACCEPTED = "ACCEPTED"
    REJECTED = "REJECTED"
    FILLED = "FILLED"
    CANCELLED = "CANCELLED"


@dataclass(frozen=True)
class BrokerCredentials:
    client_id: str
    api_key: str
    access_token: str | None = None


@dataclass(frozen=True)
class BrokerSession:
    broker: str
    client_id: str
    connected: bool
    expires_at: datetime | None = None


@dataclass(frozen=True)
class BrokerHealth:
    broker: str
    status: str
    connected: bool
    message: str


@dataclass(frozen=True)
class OrderRequest:
    symbol: str
    exchange: str
    side: OrderSide
    quantity: int
    order_type: OrderType
    product_type: ProductType
    correlation_id: str
    idempotency_key: str


@dataclass(frozen=True)
class ModifyOrderRequest:
    broker_order_id: str
    quantity: int | None = None
    price: float | None = None
    trigger_price: float | None = None


@dataclass(frozen=True)
class OrderResponse:
    broker: str
    broker_order_id: str
    status: OrderStatus
    message: str
    raw_response: dict[str, object] | None = None


@dataclass(frozen=True)
class Position:
    symbol: str
    exchange: str
    quantity: int
    average_price: float
    current_price: float
    pnl: float
    product_type: ProductType


@dataclass(frozen=True)
class BrokerOrder:
    broker_order_id: str
    symbol: str
    side: OrderSide
    quantity: int
    status: OrderStatus
    created_at: datetime


@dataclass(frozen=True)
class Funds:
    available_cash: float
    used_margin: float
    available_margin: float


class Broker(ABC):
    name: str

    @abstractmethod
    async def login(self, credentials: BrokerCredentials) -> BrokerSession:
        raise NotImplementedError

    @abstractmethod
    async def buy(self, order: OrderRequest) -> OrderResponse:
        raise NotImplementedError

    @abstractmethod
    async def sell(self, order: OrderRequest) -> OrderResponse:
        raise NotImplementedError

    @abstractmethod
    async def modify(self, order: ModifyOrderRequest) -> OrderResponse:
        raise NotImplementedError

    @abstractmethod
    async def cancel(self, broker_order_id: str) -> OrderResponse:
        raise NotImplementedError

    @abstractmethod
    async def positions(self) -> list[Position]:
        raise NotImplementedError

    @abstractmethod
    async def orders(self) -> list[BrokerOrder]:
        raise NotImplementedError

    @abstractmethod
    async def funds(self) -> Funds:
        raise NotImplementedError

    @abstractmethod
    async def health(self) -> BrokerHealth:
        raise NotImplementedError
