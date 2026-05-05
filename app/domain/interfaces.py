from abc import ABC, abstractmethod
from app.schemas.notification import NotificationPayload


class BaseNotificationService(ABC):
    @abstractmethod
    async def send(self, payload: NotificationPayload):
        pass