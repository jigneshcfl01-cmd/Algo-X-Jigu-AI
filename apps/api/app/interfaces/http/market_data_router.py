from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status

from apps.api.app.core.config import Settings, get_settings
from apps.api.app.domain.market_data.service import MarketDataError, MarketDataService
from apps.api.app.interfaces.http.response import api_response, error_response

router = APIRouter(prefix="/api/v1/market", tags=["market-data"])


def get_market_data_service(
    settings: Annotated[Settings, Depends(get_settings)],
) -> MarketDataService:
    return MarketDataService(settings)


def raise_market_data_error(error: MarketDataError) -> None:
    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail=error_response(code=error.code, message=error.message),
    )


@router.get("/providers")
def list_providers(
    service: Annotated[MarketDataService, Depends(get_market_data_service)],
):
    return api_response(
        data=[provider.model_dump() for provider in service.list_providers()],
        message="Market data providers loaded",
    )


@router.get("/health")
async def provider_health(
    service: Annotated[MarketDataService, Depends(get_market_data_service)],
    provider: str | None = Query(default=None),
):
    try:
        health = await service.health(provider)
    except MarketDataError as exc:
        raise_market_data_error(exc)
    return api_response(data=health.model_dump(), message="Market data provider health loaded")


@router.post("/connect")
async def connect_provider(
    service: Annotated[MarketDataService, Depends(get_market_data_service)],
    provider: str | None = Query(default=None),
):
    try:
        result = await service.connect(provider)
    except MarketDataError as exc:
        raise_market_data_error(exc)
    return api_response(data=result.model_dump(), message="Market data provider connected")


@router.post("/disconnect")
async def disconnect_provider(
    service: Annotated[MarketDataService, Depends(get_market_data_service)],
    provider: str | None = Query(default=None),
):
    try:
        result = await service.disconnect(provider)
    except MarketDataError as exc:
        raise_market_data_error(exc)
    return api_response(data=result.model_dump(), message="Market data provider disconnected")
