"""Application settings loaded from environment variables and a local .env file."""

from functools import lru_cache
from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    """Settings shared by the backend application."""

    application_name: str = "StudyBuddy AI"
    environment: str = "development"
    database_url: str = "sqlite:///./studybuddy.db"
    gemini_api_key: SecretStr | None = None

    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    """Return cached application settings loaded from the process environment."""
    return Settings()
