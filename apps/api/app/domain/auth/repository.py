from sqlalchemy import select
from sqlalchemy.orm import Session

from apps.api.app.domain.auth.models import RefreshToken, Role, User, UserSession


class AuthRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_role_by_name(self, name: str) -> Role | None:
        return self.db.scalar(select(Role).where(Role.name == name))

    def create_role(self, name: str, description: str, permissions: str = "[]") -> Role:
        role = Role(name=name, description=description, permissions=permissions)
        self.db.add(role)
        self.db.flush()
        return role

    def get_or_create_role(self, name: str, description: str) -> Role:
        role = self.get_role_by_name(name)
        if role:
            return role
        return self.create_role(name=name, description=description)

    def get_user_by_email(self, email: str) -> User | None:
        return self.db.scalar(select(User).where(User.email == email.lower()))

    def get_user_by_id(self, user_id: str) -> User | None:
        return self.db.get(User, user_id)

    def create_user(
        self,
        *,
        full_name: str,
        email: str,
        password_hash: str,
        role_id: str,
        tenant_id: str,
        timezone: str,
        language: str,
        phone: str | None = None,
    ) -> User:
        user = User(
            full_name=full_name,
            email=email.lower(),
            phone=phone,
            password_hash=password_hash,
            role_id=role_id,
            tenant_id=tenant_id,
            timezone=timezone,
            language=language,
        )
        self.db.add(user)
        self.db.flush()
        return user

    def create_session(
        self,
        *,
        user_id: str,
        refresh_token_id: str,
        expires_at: object,
    ) -> UserSession:
        session = UserSession(
            user_id=user_id,
            refresh_token_id=refresh_token_id,
            expires_at=expires_at,
        )
        self.db.add(session)
        self.db.flush()
        return session

    def create_refresh_token(
        self,
        *,
        token_id: str,
        user_id: str,
        session_id: str,
        expires_at: object,
    ) -> RefreshToken:
        token = RefreshToken(
            id=token_id,
            user_id=user_id,
            session_id=session_id,
            expires_at=expires_at,
        )
        self.db.add(token)
        self.db.flush()
        return token

    def get_refresh_token(self, token_id: str) -> RefreshToken | None:
        return self.db.get(RefreshToken, token_id)
