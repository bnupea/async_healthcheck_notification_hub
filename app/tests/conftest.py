import pytest
import asyncio

from httpx import AsyncClient


@pytest.fixture(scope='session')
def event_loop():
    """
    Create an instance of the event loop.
    """
    policy = asyncio.get_event_loop_policy()
    loop = policy.new_event_loop()
    yield loop
    loop.close()


@pytest.fixture(scope='function')
async def async_client():
    """
    Fixture providing an async client.
    """
    from app.main import app

    async with AsyncClient(app=app, base_url='http://test') as client:
        yield client