from datetime import UTC, datetime, timedelta
from uuid import uuid4

import jwt
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

from apps.api.app.core.config import Settings

password_hasher = PasswordHasher()


def hash_password(password: str) -> str:
    return password_hasher.hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    try:
        return password_hasher.verify(password_hash, password)
    except VerifyMismatchError:
        return False


def create_token(
    *,
    subject: str,
    tenant_id: str,
    token_type: str,
    settings: Settings,
    expires_delta: timedelta,
) -> tuple[str, datetime, str]:
    expires_at = datetime.now(UTC) + expires_delta
    token_id = str(uuid4())
    payload = {
        "sub": subject,
        "tenant_id": tenant_id,
        "type": token_type,
        "jti": token_id,
        "exp": expires_at,
        "iat": datetime.now(UTC),
    }
    token = jwt.encode(payload, settings.jwt_secret, algorithm=settings.jwt_algorithm)
    return token, expires_at, token_id


def decode_token(token: str, settings: Settings) -> dict[str, object]:
    return jwt.decode(token, settings.jwt_secret, algorithms=[settings.jwt_algorithm])
