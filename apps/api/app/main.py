from fastapi import FastAPI

from apps.api.app.interfaces.http.auth_router import router as auth_router
from apps.api.app.interfaces.http.broker_router import router as broker_router
from apps.api.app.interfaces.http.market_data_router import router as market_data_router
from apps.api.app.interfaces.http.tenant_router import router as tenant_router

app = FastAPI(
    title="AlgoX AI API",
    version="0.0.0",
    description="Enterprise White Label AI Algorithmic Trading Platform API",
)

app.include_router(auth_router)
app.include_router(broker_router)
app.include_router(market_data_router)
app.include_router(tenant_router)


@app.get("/health", tags=["system"])
async def health() -> dict[str, str]:
    return {"status": "healthy", "service": "api"}
