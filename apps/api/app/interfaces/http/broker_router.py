from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status

from apps.api.app.core.config import Settings, get_settings
from apps.api.app.domain.broker.schemas import BrokerConnectionRequest
from apps.api.app.domain.broker.service import BrokerError, BrokerService
from apps.api.app.interfaces.http.response import api_response, error_response

router = APIRouter(prefix="/api/v1/brokers", tags=["brokers"])


def get_broker_service(
    settings: Annotated[Settings, Depends(get_settings)],
) -> BrokerService:
    return BrokerService(settings)


def raise_broker_error(error: BrokerError) -> None:
    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail=error_response(code=error.code, message=error.message),
    )


@router.get("/providers")
def list_providers(
    service: Annotated[BrokerService, Depends(get_broker_service)],
):
    return api_response(
        data=[provider.model_dump() for provider in service.list_providers()],
        message="Broker providers loaded",
    )


@router.get("/health")
async def broker_health(
    service: Annotated[BrokerService, Depends(get_broker_service)],
    broker: str | None = Query(default=None),
):
    try:
        health = await service.health(broker)
    except BrokerError as exc:
        raise_broker_error(exc)
    return api_response(data=health.model_dump(), message="Broker provider health loaded")


@router.post("/connect")
async def connect_broker(
    request: BrokerConnectionRequest,
    service: Annotated[BrokerService, Depends(get_broker_service)],
    broker: str | None = Query(default=None),
):
    try:
        result = await service.connect(client_id=request.client_id, broker_name=broker)
    except BrokerError as exc:
        raise_broker_error(exc)
    return api_response(data=result.model_dump(), message="Broker provider connected")


@router.post("/disconnect")
async def disconnect_broker(
    service: Annotated[BrokerService, Depends(get_broker_service)],
    broker: str | None = Query(default=None),
):
    try:
        result = await service.disconnect(broker)
    except BrokerError as exc:
        raise_broker_error(exc)
    return api_response(data=result.model_dump(), message="Broker provider disconnected")
