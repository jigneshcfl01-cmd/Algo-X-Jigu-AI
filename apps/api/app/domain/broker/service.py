from apps.api.app.core.config import Settings
from apps.api.app.domain.broker.contracts import BrokerCredentials
from apps.api.app.domain.broker.schemas import (
    BrokerConnectionRead,
    BrokerHealthRead,
    BrokerProviderRead,
)
from apps.api.app.infrastructure.broker.registry import BrokerRegistry


class BrokerError(Exception):
    def __init__(self, code: str, message: str) -> None:
        self.code = code
        self.message = message
        super().__init__(message)


class BrokerService:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.registry = BrokerRegistry(settings)

    def list_providers(self) -> list[BrokerProviderRead]:
        default_broker = self.registry.default_broker_name()
        return [
            BrokerProviderRead(
                name=name,
                display_name=self._display_name(name),
                default=name == default_broker,
                enabled=True,
            )
            for name in self.registry.list_broker_names()
        ]

    async def health(self, broker_name: str | None = None) -> BrokerHealthRead:
        broker = self._get_broker(broker_name)
        health = await broker.health()
        return BrokerHealthRead(**health.__dict__)

    async def connect(
        self,
        *,
        client_id: str,
        broker_name: str | None = None,
    ) -> BrokerConnectionRead:
        broker = self._get_broker(broker_name)
        session = await broker.login(
            BrokerCredentials(
                client_id=client_id,
                api_key="phase-4-3-shell-key",
            )
        )
        return BrokerConnectionRead(
            broker=session.broker,
            client_id=session.client_id,
            connected=session.connected,
        )

    async def disconnect(self, broker_name: str | None = None) -> BrokerHealthRead:
        broker = self._get_broker(broker_name)
        disconnect = getattr(broker, "disconnect", None)
        if disconnect is None:
            return BrokerHealthRead(
                broker=broker.name,
                status="ready",
                connected=False,
                message="Broker adapter does not expose disconnect in Phase 4.3.",
            )
        health = await disconnect()
        return BrokerHealthRead(**health.__dict__)

    def _get_broker(self, broker_name: str | None):
        try:
            return self.registry.get_broker(broker_name)
        except KeyError as exc:
            raise BrokerError("BROKER_NOT_FOUND", "Broker provider is not configured.") from exc

    def _display_name(self, broker_name: str) -> str:
        display_names = {
            "dhan": "Dhan",
        }
        return display_names.get(broker_name, broker_name)
