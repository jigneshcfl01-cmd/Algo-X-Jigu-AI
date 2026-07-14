from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from apps.api.app.domain.tenant.schemas import (
    BrandingUpdateRequest,
    FeatureFlagUpdateRequest,
    TenantCreateRequest,
    ThemeUpdateRequest,
)
from apps.api.app.domain.tenant.service import TenantError, TenantService
from apps.api.app.infrastructure.database import get_db
from apps.api.app.interfaces.http.response import api_response, error_response

router = APIRouter(prefix="/api/v1/tenant", tags=["tenant"])


def get_tenant_service(db: Annotated[Session, Depends(get_db)]) -> TenantService:
    return TenantService(db)


def raise_tenant_error(error: TenantError) -> None:
    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail=error_response(code=error.code, message=error.message),
    )


@router.post("", status_code=status.HTTP_201_CREATED)
def create_tenant(
    request: TenantCreateRequest,
    service: Annotated[TenantService, Depends(get_tenant_service)],
):
    try:
        tenant = service.create_tenant(request)
    except TenantError as exc:
        raise_tenant_error(exc)
    return api_response(data=tenant.model_dump(), message="Tenant created successfully")


@router.get("/public-config")
def public_config(
    service: Annotated[TenantService, Depends(get_tenant_service)],
    domain: str = Query(min_length=3, max_length=255),
):
    try:
        config = service.public_config_by_domain(domain)
    except TenantError as exc:
        raise_tenant_error(exc)
    return api_response(data=config.model_dump(), message="Tenant configuration loaded")


@router.put("/{tenant_id}/branding")
def update_branding(
    tenant_id: str,
    request: BrandingUpdateRequest,
    service: Annotated[TenantService, Depends(get_tenant_service)],
):
    try:
        branding = service.update_branding(tenant_id, request)
    except TenantError as exc:
        raise_tenant_error(exc)
    return api_response(data=branding.model_dump(), message="Tenant branding updated")


@router.put("/{tenant_id}/theme")
def update_theme(
    tenant_id: str,
    request: ThemeUpdateRequest,
    service: Annotated[TenantService, Depends(get_tenant_service)],
):
    try:
        theme = service.update_theme(tenant_id, request)
    except TenantError as exc:
        raise_tenant_error(exc)
    return api_response(data=theme.model_dump(), message="Tenant theme updated")


@router.put("/{tenant_id}/feature-flags")
def update_feature_flag(
    tenant_id: str,
    request: FeatureFlagUpdateRequest,
    service: Annotated[TenantService, Depends(get_tenant_service)],
):
    try:
        flag = service.update_feature_flag(tenant_id, request)
    except TenantError as exc:
        raise_tenant_error(exc)
    return api_response(data=flag.model_dump(), message="Tenant feature flag updated")
