from app.domain.interfaces import BaseNotificationService
from app.schemas.notification import NotificationPayload
import logging

logger = logging.getLogger(__name__)


class NotificationManager:
    """
    Manage with multiple notification providers
    """

    def __init__(self, providers: list[BaseNotificationService]):
        self.providers = providers

    async def notify_all(self, payload: NotificationPayload):
        """
        Sends notification to all providers
        Error in one stops all of them
        """
        for provider in self.providers:
            try:
                success = await provider.send(payload)
                if not success:
                    logger.warning(f"Provider {provider.__class__.__name__} returned False")

            except Exception as e:
                logging.error(f"Provider {provider.__class__.__name__} failed {e}")
