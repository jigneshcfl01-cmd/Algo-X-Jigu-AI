from pydantic import BaseModel, Field


class BrokerProviderRead(BaseModel):
    name: str
    display_name: str
    default: bool
    enabled: bool


class BrokerHealthRead(BaseModel):
    broker: str
    status: str
    connected: bool
    message: str


class BrokerConnectionRequest(BaseModel):
    client_id: str = Field(min_length=1, max_length=100)


class BrokerConnectionRead(BaseModel):
    broker: str
    client_id: str
    connected: bool
