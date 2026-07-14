from fastapi.testclient import TestClient

from apps.api.app.core.config import Settings, get_settings
from apps.api.app.main import app


def build_client() -> TestClient:
    def override_get_settings() -> Settings:
        return Settings(
            ORDER_PROVIDER="dhan",
            JWT_SECRET="test-secret-with-at-least-32-bytes",  # noqa: S106
        )

    app.dependency_overrides[get_settings] = override_get_settings
    return TestClient(app)


def test_broker_provider_api_shell_flow() -> None:
    client = build_client()

    providers_response = client.get("/api/v1/brokers/providers")
    assert providers_response.status_code == 200
    assert providers_response.json()["data"] == [
        {
            "name": "dhan",
            "display_name": "Dhan",
            "default": True,
            "enabled": True,
        }
    ]

    health_response = client.get("/api/v1/brokers/health")
    assert health_response.status_code == 200
    health = health_response.json()["data"]
    assert health["broker"] == "dhan"
    assert health["status"] == "ready"
    assert health["connected"] is False

    connect_response = client.post(
        "/api/v1/brokers/connect",
        json={"client_id": "dhan-client"},
    )
    assert connect_response.status_code == 200
    assert connect_response.json()["data"] == {
        "broker": "dhan",
        "client_id": "dhan-client",
        "connected": True,
    }

    disconnect_response = client.post("/api/v1/brokers/disconnect")
    assert disconnect_response.status_code == 200
    assert disconnect_response.json()["data"]["connected"] is False

    unknown_response = client.get("/api/v1/brokers/health", params={"broker": "unknown"})
    assert unknown_response.status_code == 400

    app.dependency_overrides.clear()
