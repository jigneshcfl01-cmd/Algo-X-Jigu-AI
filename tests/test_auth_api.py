from collections.abc import Generator

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from apps.api.app.core.config import Settings, get_settings
from apps.api.app.domain.auth import models as auth_models  # noqa: F401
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

    test_jwt_secret = "test-secret-with-at-least-32-bytes"  # noqa: S105

    def override_get_settings() -> Settings:
        return Settings(
            DATABASE_URL=database_url,
            JWT_SECRET=test_jwt_secret,  # noqa: S106 - isolated test signing key.
            JWT_ACCESS_TOKEN_MINUTES=15,
            JWT_REFRESH_TOKEN_DAYS=30,
        )

    app.dependency_overrides[get_db] = override_get_db
    app.dependency_overrides[get_settings] = override_get_settings
    return TestClient(app)


def test_register_login_profile_refresh_and_logout(tmp_path) -> None:
    client = build_client(f"sqlite:///{tmp_path / 'auth.db'}")

    register_response = client.post(
        "/api/v1/auth/register",
        json={
            "full_name": "Jigu Trader",
            "email": "jigu@example.com",
            "password": "StrongPassword123!",
            "tenant_id": "tenant-alpha",
        },
    )
    assert register_response.status_code == 201
    register_payload = register_response.json()
    assert register_payload["success"] is True
    assert register_payload["data"]["access_token"]
    assert register_payload["data"]["refresh_token"]

    duplicate_response = client.post(
        "/api/v1/auth/register",
        json={
            "full_name": "Jigu Trader",
            "email": "jigu@example.com",
            "password": "StrongPassword123!",
            "tenant_id": "tenant-alpha",
        },
    )
    assert duplicate_response.status_code == 400

    login_response = client.post(
        "/api/v1/auth/login",
        json={"email": "jigu@example.com", "password": "StrongPassword123!"},
    )
    assert login_response.status_code == 200
    login_tokens = login_response.json()["data"]

    profile_response = client.get(
        "/api/v1/auth/profile",
        headers={
            "Authorization": f"Bearer {login_tokens['access_token']}",
            "X-Tenant-ID": "tenant-alpha",
        },
    )
    assert profile_response.status_code == 200
    assert profile_response.json()["data"]["email"] == "jigu@example.com"

    wrong_tenant_response = client.get(
        "/api/v1/auth/profile",
        headers={
            "Authorization": f"Bearer {login_tokens['access_token']}",
            "X-Tenant-ID": "tenant-beta",
        },
    )
    assert wrong_tenant_response.status_code == 403

    refresh_response = client.post(
        "/api/v1/auth/refresh",
        json={"refresh_token": login_tokens["refresh_token"]},
    )
    assert refresh_response.status_code == 200
    assert refresh_response.json()["data"]["access_token"]

    logout_response = client.post(
        "/api/v1/auth/logout",
        json={"refresh_token": login_tokens["refresh_token"]},
    )
    assert logout_response.status_code == 200

    revoked_refresh_response = client.post(
        "/api/v1/auth/refresh",
        json={"refresh_token": login_tokens["refresh_token"]},
    )
    assert revoked_refresh_response.status_code == 400

    app.dependency_overrides.clear()
