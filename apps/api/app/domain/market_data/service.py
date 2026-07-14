from apps.api.app.core.config import Settings
from apps.api.app.domain.market_data.schemas import (
    MarketConnectionRead,
    MarketProviderHealthRead,
    MarketProviderRead,
)
from apps.api.app.infrastructure.market_data.registry import MarketProviderRegistry


class MarketDataError(Exception):
    def __init__(self, code: str, message: str) -> None:
        self.code = code
        self.message = message
        super().__init__(message)


class MarketDataService:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.registry = MarketProviderRegistry(settings)

    def list_providers(self) -> list[MarketProviderRead]:
        default_provider = self.registry.default_provider_name()
        return [
            MarketProviderRead(
                name=name,
                display_name=self._display_name(name),
                default=name == default_provider,
                enabled=True,
            )
            for name in self.registry.list_provider_names()
        ]

    async def health(self, provider_name: str | None = None) -> MarketProviderHealthRead:
        provider = self._get_provider(provider_name)
        health = await provider.health()
        return MarketProviderHealthRead(**health.__dict__)

    async def connect(self, provider_name: str | None = None) -> MarketConnectionRead:
        provider = self._get_provider(provider_name)
        result = await provider.connect()
        return MarketConnectionRead(**result.__dict__)

    async def disconnect(self, provider_name: str | None = None) -> MarketConnectionRead:
        provider = self._get_provider(provider_name)
        result = await provider.disconnect()
        return MarketConnectionRead(**result.__dict__)

    def _get_provider(self, provider_name: str | None):
        try:
            return self.registry.get_provider(provider_name)
        except KeyError as exc:
            raise MarketDataError(
                "MARKET_PROVIDER_NOT_FOUND", "Market provider is not configured."
            ) from exc

    def _display_name(self, provider_name: str) -> str:
        display_names = {
            "angel_one": "Angel One",
        }
        return display_names.get(provider_name, provider_name)
