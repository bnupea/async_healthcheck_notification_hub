from datetime import datetime, timezone

import httpx
import time

from app.core.config import settings
from app.schemas.health import ServiceTarget, HealthCheckResponse


class HealthCheckService:
    async def check_target(self, target: ServiceTarget) -> HealthCheckResponse:
        timeout = httpx.Timeout(
            connect=settings.httpx.connect_timeout,
            read=settings.httpx.read_timeout,
            write=settings.httpx.write_timeout,
            pool=settings.httpx.timeout,
        )

        start = time.time()

        try:
            async with httpx.AsyncClient(timeout=timeout, follow_redirects=True) as client:
                resp = await client.get(str(target.url))

            elapsed = time.time() - start
            expected = target.expected_status
            status= resp.status_code

            return HealthCheckResponse(
                service_name=target.name,
                status_code=status,
                is_alive=status == expected,
                response_time=elapsed,
                timestamp=datetime.now(timezone.utc),
            )
        except (httpx.TimeoutException, httpx.ConnectError, httpx.RequestError) as e:
            elapsed = time.time() - start

            return HealthCheckResponse(
                service_name=target.name,
                status_code=None,
                is_alive=False,
                response_time=elapsed,
                timestamp=datetime.utcnow(),
            )
        except Exception as e:
            elapsed = time.time() - start

            return HealthCheckResponse(
                service_name=target.name,
                status_code=None,
                is_alive=False,
                response_time=elapsed,
                timestamp=datetime.now(timezone.utc),
            )