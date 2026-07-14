from fastapi.testclient import TestClient

from apps.api.app.core.config import Settings, get_settings
from apps.api.app.main import app


def build_client() -> TestClient:
    def override_get_settings() -> Settings:
        return Settings(
            MARKET_PROVIDER="angel_one",
            JWT_SECRET="test-secret-with-at-least-32-bytes",  # noqa: S106
        )

    app.dependency_overrides[get_settings] = override_get_settings
    return TestClient(app)


def test_market_data_provider_list_health_and_lifecycle() -> None:
    client = build_client()

    providers_response = client.get("/api/v1/market/providers")
    assert providers_response.status_code == 200
    providers = providers_response.json()["data"]
    assert providers == [
        {
            "name": "angel_one",
            "display_name": "Angel One",
            "default": True,
            "enabled": True,
        }
    ]

    health_response = client.get("/api/v1/market/health")
    assert health_response.status_code == 200
    health = health_response.json()["data"]
    assert health["provider"] == "angel_one"
    assert health["status"] == "ready"
    assert health["connected"] is False

    connect_response = client.post("/api/v1/market/connect")
    assert connect_response.status_code == 200
    assert connect_response.json()["data"]["connected"] is True

    disconnect_response = client.post("/api/v1/market/disconnect")
    assert disconnect_response.status_code == 200
    assert disconnect_response.json()["data"]["connected"] is False

    unknown_response = client.get("/api/v1/market/health", params={"provider": "unknown"})
    assert unknown_response.status_code == 400

    app.dependency_overrides.clear()
