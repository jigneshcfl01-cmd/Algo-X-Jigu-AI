from apps.api.app.core.config import Settings
from apps.api.app.domain.market_data.contracts import MarketProvider
from apps.api.app.infrastructure.market_data.angel_provider import AngelMarketProvider


class MarketProviderRegistry:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self._providers: dict[str, MarketProvider] = {
            AngelMarketProvider.name: AngelMarketProvider(settings),
        }

    def list_provider_names(self) -> list[str]:
        return sorted(self._providers.keys())

    def get_provider(self, provider_name: str | None = None) -> MarketProvider:
        resolved_name = provider_name or self.settings.market_provider
        provider = self._providers.get(resolved_name)
        if provider is None:
            raise KeyError(resolved_name)
        return provider

    def default_provider_name(self) -> str:
        return self.settings.market_provider
