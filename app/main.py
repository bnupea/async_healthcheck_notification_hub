from fastapi import FastAPI
from app.core.config import settings
from app.api import monitoring

app = FastAPI(
    title=settings.app_name,
    debug=settings.debug,
    version="1.0.0",
)

app.include_router(monitoring.router)


@app.get("/")
async def root():
    return {
        "message": "Welcome to Async Health Check & Notification Hub",
        "docs": "/docs",
    }