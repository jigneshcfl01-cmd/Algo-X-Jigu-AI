from typing import Annotated

from fastapi import APIRouter, Depends, Header, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from apps.api.app.core.config import Settings, get_settings
from apps.api.app.domain.auth.schemas import (
    LoginRequest,
    LogoutRequest,
    RefreshRequest,
    RegisterRequest,
    UserRead,
)
from apps.api.app.domain.auth.service import AuthError, AuthService
from apps.api.app.infrastructure.database import get_db
from apps.api.app.interfaces.http.response import api_response, error_response

router = APIRouter(prefix="/api/v1/auth", tags=["auth"])
bearer = HTTPBearer(auto_error=False)


def get_auth_service(
    db: Annotated[Session, Depends(get_db)],
    settings: Annotated[Settings, Depends(get_settings)],
) -> AuthService:
    return AuthService(db, settings)


def raise_auth_error(error: AuthError) -> None:
    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail=error_response(code=error.code, message=error.message),
    )


@router.post("/register", status_code=status.HTTP_201_CREATED)
def register(
    request: RegisterRequest,
    service: Annotated[AuthService, Depends(get_auth_service)],
):
    try:
        token_pair = service.register(request)
    except AuthError as exc:
        raise_auth_error(exc)
    return api_response(data=token_pair.model_dump(), message="User registered successfully")


@router.post("/login")
def login(
    request: LoginRequest,
    service: Annotated[AuthService, Depends(get_auth_service)],
):
    try:
        token_pair = service.login(request)
    except AuthError as exc:
        raise_auth_error(exc)
    return api_response(data=token_pair.model_dump(), message="Login successful")


@router.post("/refresh")
def refresh(
    request: RefreshRequest,
    service: Annotated[AuthService, Depends(get_auth_service)],
):
    try:
        token_pair = service.refresh(request.refresh_token)
    except AuthError as exc:
        raise_auth_error(exc)
    return api_response(data=token_pair.model_dump(), message="Token refreshed")


@router.post("/logout")
def logout(
    request: LogoutRequest,
    service: Annotated[AuthService, Depends(get_auth_service)],
):
    try:
        service.logout(request.refresh_token)
    except AuthError as exc:
        raise_auth_error(exc)
    return api_response(message="Logout successful")


@router.get("/profile")
def profile(
    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(bearer)],
    service: Annotated[AuthService, Depends(get_auth_service)],
    x_tenant_id: Annotated[str | None, Header(alias="X-Tenant-ID")] = None,
):
    if not credentials:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=error_response(code="UNAUTHENTICATED", message="Bearer token is required."),
        )
    try:
        user = service.current_user(credentials.credentials)
    except AuthError as exc:
        raise_auth_error(exc)
    if x_tenant_id and user.tenant_id != x_tenant_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=error_response(code="TENANT_FORBIDDEN", message="Tenant access denied."),
        )
    return api_response(data=UserRead.model_validate(user).model_dump(), message="Profile loaded")
