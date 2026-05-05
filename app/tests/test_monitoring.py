import pytest
import httpx
import respx
from httpx import Response, ASGITransport

from app.main import app


@pytest.mark.asyncio
@respx.mock
async def test_add_service_check_success():
    """
    POST /monitoring/checks with successful response (200 OK)
    """
    external_url = "https://example.com/health"
    respx.get(external_url).mock(return_value=Response(200, text="OK"))

    transport = ASGITransport(app=app)

    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.post(
            "/monitoring/check",
            json={
                "name": "Example Service",
                "url": external_url,
                "interval": 30,
                "expected_status": 200,
            },
        )

        assert response.status_code == 202

        data = response.json()
        assert data["status"] == "ok"
        assert data["service"] == "Example Service"
        assert data["url"] == external_url
        assert data["interval"] == 30


@pytest.mark.asyncio
@respx.mock
async def test_add_service_check_failure():
    """
    POST /monitoring/checks with failed response (500 Error)
    """
    external_url = "https://broken-service.com/api"
    respx.get(external_url).mock(return_value=Response(500, text="Internal Server Error"))

    transport = ASGITransport(app=app)

    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.post(
            "/monitoring/check",
            json={
                "name": "Broken Service",
                "url": external_url,
                "interval": 60,
                "expected_status": 200,
            },
        )

        assert response.status_code == 202

        data = response.json()
        assert data["status"] == "ok"
        assert data["service"] == "Broken Service"


@pytest.mark.asyncio
@respx.mock
async def test_add_service_check_network_error():
    """
    POST /monitoring/checks with network error (ConnectError)
    """
    external_url = "https://unreachable-service.com"
    respx.get(external_url).mock(side_effect=httpx.ConnectError("Connection refused"))

    transport = ASGITransport(app=app)

    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.post(
            "/monitoring/check",
            json={
                "name": "Unreachable Service",
                "url": external_url,
                "interval": 15,
                "expected_status": 200,
            },
        )

        assert response.status_code == 202
        assert response.json()["status"] == "ok"


@pytest.mark.asyncio
@respx.mock
async def test_add_service_sync():
    """
    POST /monitoring/checks/sync with synchronous response
    """
    async with respx.mock:
        external_url = "https://api.example.com/status"
        respx.get(external_url).mock(return_value=Response(200, json={"status": "OK"}))

        transport = ASGITransport(app=app)

        async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
            response = await client.post(
                "/monitoring/check/sync",
                json={
                    "name": "API Status Check",
                    "url": external_url,
                    "interval": 10,
                    "expected_status": 200,
                },
            )

            assert response.status_code == 200

            data = response.json()
            assert data["service_name"] == "API Status Check"
            assert data["is_alive"] is True
            assert data["status_code"] == 200
            assert "response_time" in data
            assert "timestamp" in data


@pytest.mark.asyncio
async def test_system_health_endpoint():
    """
    GET /monitoring/health for API check
    """
    transport = ASGITransport(app=app)

    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/monitoring/health")

        assert response.status_code == 200

        data = response.json()
        assert data["status"] == "healthy"
        assert "timestamp" in data
        assert "service" in data