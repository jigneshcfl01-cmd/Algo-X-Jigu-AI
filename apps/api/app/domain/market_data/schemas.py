from pydantic import BaseModel


class MarketProviderRead(BaseModel):
    name: str
    display_name: str
    default: bool
    enabled: bool


class MarketProviderHealthRead(BaseModel):
    provider: str
    status: str
    connected: bool
    message: str


class MarketConnectionRead(BaseModel):
    provider: str
    status: str
    connected: bool
    message: str
