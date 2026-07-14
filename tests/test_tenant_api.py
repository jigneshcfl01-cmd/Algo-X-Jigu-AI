from collections.abc import Generator

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from apps.api.app.domain.auth import models as auth_models  # noqa: F401
from apps.api.app.domain.tenant import models as tenant_models  # noqa: F401
from apps.api.app.infrastructure.database import Base, get_db
from apps.api.app.main import app


def build_client(database_url: str) -> TestClient:
    engine = create_engine(database_url, connect_args={"check_same_thread": False})
    TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
    Base.metadata.create_all(bind=engine)

    def override_get_db() -> Generator[Session]:
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    return TestClient(app)


def test_tenant_branding_theme_and_feature_flag_flow(tmp_path) -> None:
    client = build_client(f"sqlite:///{tmp_path / 'tenant.db'}")

    create_response = client.post(
        "/api/v1/tenant",
        json={
            "company_name": "Jigu Capital",
            "slug": "jigu-capital",
            "domain": "trade.jigu.example",
            "support_email": "support@jigu.example",
        },
    )
    assert create_response.status_code == 201
    tenant = create_response.json()["data"]
    assert tenant["company_name"] == "Jigu Capital"
    assert tenant["domain"] == "trade.jigu.example"

    duplicate_response = client.post(
        "/api/v1/tenant",
        json={
            "company_name": "Jigu Capital Duplicate",
            "slug": "jigu-capital",
            "domain": "duplicate.jigu.example",
        },
    )
    assert duplicate_response.status_code == 400

    config_response = client.get(
        "/api/v1/tenant/public-config",
        params={"domain": "trade.jigu.example"},
    )
    assert config_response.status_code == 200
    config = config_response.json()["data"]
    assert config["branding"]["app_name"] == "Jigu Capital"
    assert config["feature_flags"][0]["name"] == "paperTrading"

    branding_response = client.put(
        f"/api/v1/tenant/{tenant['id']}/branding",
        json={
            "app_name": "Jigu Pro",
            "primary_color": "#EF4444",
            "secondary_color": "#06B6D4",
            "accent_color": "#22C55E",
        },
    )
    assert branding_response.status_code == 200
    assert branding_response.json()["data"]["app_name"] == "Jigu Pro"
    assert branding_response.json()["data"]["primary_color"] == "#EF4444"

    theme_response = client.put(
        f"/api/v1/tenant/{tenant['id']}/theme",
        json={
            "mode": "dark",
            "font_family": "Inter",
            "radius": "8px",
            "design_tokens_json": '{"background":"#09090B"}',
        },
    )
    assert theme_response.status_code == 200
    assert theme_response.json()["data"]["font_family"] == "Inter"

    flag_response = client.put(
        f"/api/v1/tenant/{tenant['id']}/feature-flags",
        json={
            "name": "realTrading",
            "enabled": True,
            "description": "Enable live trading for approved tenant",
        },
    )
    assert flag_response.status_code == 200
    assert flag_response.json()["data"]["enabled"] is True

    updated_config_response = client.get(
        "/api/v1/tenant/public-config",
        params={"domain": "trade.jigu.example"},
    )
    assert updated_config_response.status_code == 200
    updated_config = updated_config_response.json()["data"]
    assert updated_config["branding"]["app_name"] == "Jigu Pro"
    assert any(
        flag["name"] == "realTrading" and flag["enabled"]
        for flag in updated_config["feature_flags"]
    )

    app.dependency_overrides.clear()
