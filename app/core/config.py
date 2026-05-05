from pydantic_settings import BaseSettings, SettingsConfigDict


class RedisSettings(BaseSettings):
    host: str = "localhost"
    port: int = 6379
    db: int = 0
    password: str | None = None
    ssl: bool = False


class HTTPXSettings(BaseSettings):
    timeout: float= 5.0
    connect_timeout: float = 5.0
    read_timeout: float = 5.0
    write_timeout: float = 5.0



class Settings(BaseSettings):
    # Base settings
    app_name: str = "Async Health Check & Notification Hub"
    debug: bool = False

    # Redis
    redis: RedisSettings = RedisSettings()

    #HTTPX timeouts
    httpx: HTTPXSettings = HTTPXSettings(
        timeout=5.0,
        connect_timeout=5.0,
        read_timeout=5.0,
        write_timeout=5.0,
    )

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        env_nested_delimiter="__"
    )

settings = Settings()