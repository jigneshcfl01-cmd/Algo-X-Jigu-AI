from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_env: str = Field(default="development", alias="APP_ENV")
    app_name: str = Field(default="AlgoX AI", alias="APP_NAME")
    database_url: str = Field(
        default="sqlite:///./algox_dev.db",
        alias="DATABASE_URL",
    )
    jwt_secret: str = Field(default="change-me", alias="JWT_SECRET")
    jwt_algorithm: str = Field(default="HS256", alias="JWT_ALGORITHM")
    jwt_access_token_minutes: int = Field(default=15, alias="JWT_ACCESS_TOKEN_MINUTES")
    jwt_refresh_token_days: int = Field(default=30, alias="JWT_REFRESH_TOKEN_DAYS")
    market_provider: str = Field(default="angel_one", alias="MARKET_PROVIDER")
    angel_market_rest_url: str = Field(
        default="https://apiconnect.angelone.in",
        alias="ANGEL_MARKET_REST_URL",
    )
    angel_market_websocket_url: str = Field(
        default="wss://smartapisocket.angelone.in",
        alias="ANGEL_MARKET_WEBSOCKET_URL",
    )
    order_provider: str = Field(default="dhan", alias="ORDER_PROVIDER")
    dhan_broker_rest_url: str = Field(
        default="https://api.dhan.co",
        alias="DHAN_BROKER_REST_URL",
    )

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


@lru_cache
def get_settings() -> Settings:
    return Settings()
