from apps.api.app.core.config import Settings
from apps.api.app.domain.market_data.contracts import Candle, MarketProvider, MarketProviderHealth


class AngelMarketProvider(MarketProvider):
    name = "angel_one"

    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self._connected = False

    async def connect(self) -> MarketProviderHealth:
        self._connected = True
        return MarketProviderHealth(
            provider=self.name,
            status="connected",
            connected=True,
            message="Angel One market data adapter initialized.",
        )

    async def disconnect(self) -> MarketProviderHealth:
        self._connected = False
        return MarketProviderHealth(
            provider=self.name,
            status="disconnected",
            connected=False,
            message="Angel One market data adapter disconnected.",
        )

    async def get_historical(self, symbol: str, timeframe: str) -> list[Candle]:
        raise NotImplementedError(
            "Angel One historical data integration begins after SDK approval."
        )

    async def subscribe(self, symbol: str) -> None:
        if not symbol:
            raise ValueError("Symbol is required.")

    async def unsubscribe(self, symbol: str) -> None:
        if not symbol:
            raise ValueError("Symbol is required.")

    async def get_ltp(self, symbol: str) -> float:
        raise NotImplementedError("Angel One LTP integration begins after SDK approval.")

    async def get_candle(self, symbol: str, timeframe: str) -> Candle | None:
        raise NotImplementedError("Angel One candle integration begins after SDK approval.")

    async def health(self) -> MarketProviderHealth:
        message = (
            "Angel One adapter shell is available. Live credentials are not configured in Phase 3."
        )
        return MarketProviderHealth(
            provider=self.name,
            status="ready" if not self._connected else "connected",
            connected=self._connected,
            message=message,
        )
