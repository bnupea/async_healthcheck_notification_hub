from typing import Annotated
from datetime import datetime
from pydantic import BaseModel, HttpUrl, Field

positive_interval = Annotated[int, Field(gt=0, description="Interval in seconds, should be higher than 0")]


class ServiceTarget(BaseModel):
    name: str
    url: HttpUrl
    interval: positive_interval
    expected_status: int = 200


class HealthCheckResponse(BaseModel):
    service_name: str
    status_code: int | None
    is_alive: bool
    response_time: float
    timestamp: datetime