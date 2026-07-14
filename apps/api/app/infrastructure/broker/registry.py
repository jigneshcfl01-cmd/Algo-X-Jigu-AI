from apps.api.app.core.config import Settings
from apps.api.app.domain.broker.contracts import Broker
from apps.api.app.infrastructure.broker.dhan_adapter import DhanBrokerAdapter


class BrokerRegistry:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self._brokers: dict[str, Broker] = {
            DhanBrokerAdapter.name: DhanBrokerAdapter(settings),
        }

    def list_broker_names(self) -> list[str]:
        return sorted(self._brokers.keys())

    def default_broker_name(self) -> str:
        return self.settings.order_provider

    def get_broker(self, broker_name: str | None = None) -> Broker:
        resolved_name = broker_name or self.settings.order_provider
        broker = self._brokers.get(resolved_name)
        if broker is None:
            raise KeyError(resolved_name)
        return broker
