from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_FILE = ROOT / "apps/api/alembic/versions/0003_broker_account_model.sql"
DOC_FILE = ROOT / "docs/database/phase-7-broker-account-model.md"


def test_broker_account_model_reference_files_exist() -> None:
    assert SCHEMA_FILE.exists()
    assert DOC_FILE.exists()


def test_broker_account_model_defines_required_tables() -> None:
    schema = SCHEMA_FILE.read_text(encoding="utf-8")

    assert "CREATE TABLE broker_accounts" in schema
    assert "CREATE TABLE broker_tokens" in schema
    assert "CREATE TABLE broker_logs" in schema


def test_broker_account_model_is_tenant_and_user_scoped() -> None:
    schema = SCHEMA_FILE.read_text(encoding="utf-8")

    assert "tenant_id VARCHAR(36) NOT NULL REFERENCES tenants(id)" in schema
    assert "user_id VARCHAR(36) NOT NULL REFERENCES users(id)" in schema


def test_broker_token_model_uses_encrypted_secret_fields_only() -> None:
    schema = SCHEMA_FILE.read_text(encoding="utf-8")

    assert "encrypted_api_key" in schema
    assert "encrypted_access_token" in schema
    assert "encrypted_refresh_token" in schema
    assert " api_key " not in schema
    assert " access_token " not in schema
    assert " refresh_token " not in schema
