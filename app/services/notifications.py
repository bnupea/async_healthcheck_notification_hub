import asyncio
import logging

import httpx

from app.domain.interfaces import BaseNotificationService
from app.schemas.notification import NotificationPayload

logger = logging.getLogger(__name__)


class EmailNotificationService(BaseNotificationService):
    """
    Asychronous email notification service.
    Send imitation by asyncio.sleep.
    """

    async def send(self, payload: NotificationPayload) -> bool:
        try:
            logger.info(f"[Email] send notification for {payload.service_name}")

            await asyncio.sleep(2)

            subject = f"⚠️ Alert: {payload.service_name} is {'DOWN' if not payload.is_alive else 'UP'}"
            body = f"""
                        Service: {payload.service_name}
                        URL: {payload.url}
                        Status: {'❌ DOWN' if not payload.is_alive else '✅ UP'}
                        Status Code: {payload.status_code or 'N/A'}
                        Timestamp: {payload.timestamp}
                        Error: {payload.error_message or 'None'}
                        """

            logger.info(
                f"[EMAIL] Письмо отправлено на {payload.recipient}\n"
                f"Subject: {subject}\n"
                f"Body: {body}"
            )
            return True
        except Exception as e:
            logger.error(
                f"[Email] Had been failed to send for {payload.service_name}: {type(e).__name__} : {e}"
            )
            return False


class WebhookNotificationService(BaseNotificationService):
    """
    Example for Webhook notification service.
    """

    def __init__(self, webhook_url: str):
        self.webhook_url = webhook_url

    async def send(self, payload: NotificationPayload)-> bool:
        try:
            logger.info(f"[Webhook] send notification for {self.webhook_url}")
            await asyncio.sleep(1)

            # We can use here httpx for real POST-request
            # async with httpx.AsyncClient().get(self.webhook_url) as client:
            #     await client.post(self.webhook_url, json=payload.model_dump())

            logger.info(f"[Webhook] send notification for {self.webhook_url} is successfully sent")
            return True

        except Exception as e:
            logger.error(f"[Webhook] error: {e}")
            return False
