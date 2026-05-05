from app.services.monitoring import HealthCheckService
from app.services.notifications import EmailNotificationService, WebhookNotificationService
from app.services.notification_manager import NotificationManager


def get_healthcheck_service():
    """
    Dependency for HealthCheckService injection
    """
    return HealthCheckService()

def get_email_notification_service():
    """
    Dependency for EmailNotificationService injection
    """
    return EmailNotificationService()

def get_notification_manager():
    """
    Dependency for NotificationManager
    """
    providers = [
        EmailNotificationService(),
        # WebhookNotificationService()
    ]
    return NotificationManager(providers)

