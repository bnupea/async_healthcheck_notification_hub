from fastapi import APIRouter, BackgroundTasks, Depends
from datetime import datetime, timezone
import logging

from app.schemas.health import ServiceTarget, HealthCheckResponse
from app.schemas.notification import NotificationPayload
from app.services.monitoring import HealthCheckService
from app.services.notification_manager import NotificationManager
from app.dependencies import get_healthcheck_service, get_notification_manager

router = APIRouter(prefix="/monitoring", tags=["Monitoring"])
logger = logging.getLogger(__name__)


async def process_healthcheck_and_notify(
        target: ServiceTarget,
        healthcheck_service: HealthCheckService,
        notification_manager: NotificationManager,
):
    """
    Background task: checks service and send notification if needed
    """
    try:
        result = await healthcheck_service.check_target(target)

        logger.info(
            f"[Background] Checking {target.name}: "
            f"is_alive={result.is_alive}, status={result.status}"
        )

        if not result.is_alive:
            notification_payload = NotificationPayload(
                service_name=target.name,
                status_code=result.status,
                is_alive=result.is_alive,
                timestamp=result.timestamp,
                url=str(target.url),
                error_message="Service is unreachable or status code mismatch",
                recipient="admin@example.com"
            )

            await notification_manager.notify_all(notification_payload)
            logger.warning(f"[Background] Notification sent to {target.name}")

    except Exception as e:
        logger.error(f"[Background] Critical error with {target.name}: {e}")

@router.post("/check", response_model=dict, status_code=202)
async def add_service_check(
        target: ServiceTarget,
        background_tasks: BackgroundTasks,
        healthcheck_service: HealthCheckService = Depends(get_healthcheck_service),
        notification_manager: NotificationManager = Depends(get_notification_manager),
):
    """
    Adding service to health check

    - ServiceTarget
    - Checking with BackgroundTasks
    - Returns 202 Accepted immediately
    """
    logger.info(f"[API] Get the response on monitoring: {target.name}, ({target.url})")

    background_tasks.add_task(
        process_healthcheck_and_notify,
        target,
        healthcheck_service,
        notification_manager,
    )
    return {
        "status": "ok",
        "message": f"Health check for target {target.name} has been added",
        "service": target.name,
        "url": str(target.url),
        "interval": target.interval,
    }


@router.post("/check/sync", response_model=HealthCheckResponse)
async def check_service_now(
        target: ServiceTarget,
        healthcheck_service: HealthCheckService = Depends(get_healthcheck_service),
):
    """
    Sync check one service (without background tasks)

    - Does checking immediately
    - Returns result immediately
    """
    logger.info(f"[API] Sync check: {target.name}, ({target.url})")

    result = await healthcheck_service.check_target(target)

    return result

@router.get("/health", response_model=dict)
async def system_health():
    """
    Endpoint for check API monitoring service
    """
    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc),
        "service": "Async Health Check & Notification Hub",
    }