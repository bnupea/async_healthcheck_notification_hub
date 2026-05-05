from pydantic import BaseModel, EmailStr
from datetime import datetime


class NotificationPayload(BaseModel):
    service_name: str
    status_code: int | None
    is_alive: bool
    timestamp: datetime
    url: str
    error_message: str | None = None
    recipient: EmailStr