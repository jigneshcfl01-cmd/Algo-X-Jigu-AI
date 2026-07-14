from datetime import UTC, datetime, timedelta

import jwt
from sqlalchemy.orm import Session

from apps.api.app.core.config import Settings
from apps.api.app.core.security import create_token, decode_token, hash_password, verify_password
from apps.api.app.domain.auth.repository import AuthRepository
from apps.api.app.domain.auth.schemas import LoginRequest, RegisterRequest, TokenPair


class AuthError(Exception):
    def __init__(self, code: str, message: str) -> None:
        self.code = code
        self.message = message
        super().__init__(message)


class AuthService:
    def __init__(self, db: Session, settings: Settings) -> None:
        self.db = db
        self.settings = settings
        self.repository = AuthRepository(db)

    def register(self, request: RegisterRequest) -> TokenPair:
        existing = self.repository.get_user_by_email(str(request.email))
        if existing:
            raise AuthError("EMAIL_ALREADY_REGISTERED", "A user with this email already exists.")

        role = self.repository.get_or_create_role("trader", "Default trader role")
        user = self.repository.create_user(
            full_name=request.full_name,
            email=str(request.email),
            phone=request.phone,
            password_hash=hash_password(request.password),
            role_id=role.id,
            tenant_id=request.tenant_id,
            timezone=request.timezone,
            language=request.language,
        )
        token_pair = self._issue_tokens(user.id, user.tenant_id)
        self.db.commit()
        return token_pair

    def login(self, request: LoginRequest) -> TokenPair:
        user = self.repository.get_user_by_email(str(request.email))
        if not user or not verify_password(request.password, user.password_hash):
            raise AuthError("INVALID_CREDENTIALS", "Invalid email or password.")
        if user.status != "active":
            raise AuthError("USER_INACTIVE", "User account is not active.")

        token_pair = self._issue_tokens(user.id, user.tenant_id)
        self.db.commit()
        return token_pair

    def refresh(self, refresh_token: str) -> TokenPair:
        payload = self._decode_expected_token(refresh_token, "refresh")
        token_id = str(payload["jti"])
        stored_token = self.repository.get_refresh_token(token_id)
        if not stored_token or stored_token.revoked:
            raise AuthError("REFRESH_TOKEN_REVOKED", "Refresh token is not valid.")

        user = self.repository.get_user_by_id(str(payload["sub"]))
        if not user:
            raise AuthError("USER_NOT_FOUND", "User no longer exists.")

        token_pair = self._issue_tokens(user.id, user.tenant_id)
        self.db.commit()
        return token_pair

    def current_user(self, access_token: str):
        payload = self._decode_expected_token(access_token, "access")
        user = self.repository.get_user_by_id(str(payload["sub"]))
        if not user:
            raise AuthError("USER_NOT_FOUND", "User no longer exists.")
        return user

    def logout(self, refresh_token: str) -> None:
        payload = self._decode_expected_token(refresh_token, "refresh")
        stored_token = self.repository.get_refresh_token(str(payload["jti"]))
        if stored_token:
            stored_token.revoked = True
            self.db.commit()

    def _issue_tokens(self, user_id: str, tenant_id: str) -> TokenPair:
        access_seconds = self.settings.jwt_access_token_minutes * 60
        access_token, _, _ = create_token(
            subject=user_id,
            tenant_id=tenant_id,
            token_type="access",  # noqa: S106 - JWT type label, not a password.
            settings=self.settings,
            expires_delta=timedelta(minutes=self.settings.jwt_access_token_minutes),
        )
        refresh_token, refresh_expires_at, refresh_token_id = create_token(
            subject=user_id,
            tenant_id=tenant_id,
            token_type="refresh",  # noqa: S106 - JWT type label, not a password.
            settings=self.settings,
            expires_delta=timedelta(days=self.settings.jwt_refresh_token_days),
        )
        session = self.repository.create_session(
            user_id=user_id,
            refresh_token_id=refresh_token_id,
            expires_at=refresh_expires_at,
        )
        self.repository.create_refresh_token(
            token_id=refresh_token_id,
            user_id=user_id,
            session_id=session.id,
            expires_at=refresh_expires_at,
        )
        return TokenPair(
            access_token=access_token,
            refresh_token=refresh_token,
            expires_in_seconds=access_seconds,
        )

    def _decode_expected_token(self, token: str, token_type: str) -> dict[str, object]:
        try:
            payload = decode_token(token, self.settings)
        except jwt.PyJWTError as exc:
            raise AuthError("INVALID_TOKEN", "Token is invalid.") from exc
        if payload.get("type") != token_type:
            raise AuthError("INVALID_TOKEN_TYPE", "Token type is invalid.")
        expires_at = datetime.fromtimestamp(float(payload["exp"]), tz=UTC)
        if expires_at <= datetime.now(UTC):
            raise AuthError("TOKEN_EXPIRED", "Token has expired.")
        return payload
