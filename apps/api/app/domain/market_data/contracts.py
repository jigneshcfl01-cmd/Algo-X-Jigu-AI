from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Candle:
    symbol: str
    timeframe: str
    open: float
    high: float
    low: float
    close: float
    volume: int
    timestamp: datetime


@dataclass(frozen=True)
class MarketProviderHealth:
    provider: str
    status: str
    connected: bool
    message: str


class MarketProvider(ABC):
    name: str

    @abstractmethod
    async def connect(self) -> MarketProviderHealth:
        raise NotImplementedError

    @abstractmethod
    async def disconnect(self) -> MarketProviderHealth:
        raise NotImplementedError

    @abstractmethod
    async def get_historical(self, symbol: str, timeframe: str) -> list[Candle]:
        raise NotImplementedError

    @abstractmethod
    async def subscribe(self, symbol: str) -> None:
        raise NotImplementedError

    @abstractmethod
    async def unsubscribe(self, symbol: str) -> None:
        raise NotImplementedError

    @abstractmethod
    async def get_ltp(self, symbol: str) -> float:
        raise NotImplementedError

    @abstractmethod
    async def get_candle(self, symbol: str, timeframe: str) -> Candle | None:
        raise NotImplementedError

    @abstractmethod
    async def health(self) -> MarketProviderHealth:
        raise NotImplementedError
