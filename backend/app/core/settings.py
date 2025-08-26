"""Base settings for the application."""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "backend"
    API_STR: str = "/api/v1"
    BACKEND_NO_UNIFORM_RETURN: list[str] = [f"{API_STR}/openapi.json", "/docs"]
    BACKEND_CORS_ORIGINS: list[str] = ["*"]
    WORK_DIR: str = "./"
    DEBUG: bool = True
    DEVICE: str = "cpu"

    class Config:
        env_file = ".env"
        case_sensitive = True
        extra = "ignore"


settings = Settings()
