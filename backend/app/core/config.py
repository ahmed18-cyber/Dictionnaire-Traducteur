"""Application settings loaded from environment variables."""

from dataclasses import dataclass, field
from functools import lru_cache
import math
import os


def _parse_csv_env(name: str, default: list[str]) -> list[str]:
    raw_value = os.getenv(name)
    if not raw_value:
        return default
    return [item.strip() for item in raw_value.split(",") if item.strip()]


def _parse_float_env(name: str, default: float) -> float:
    raw_value = os.getenv(name)
    if not raw_value:
        return default
    try:
        value = float(raw_value)
    except ValueError:
        return default
    return value if math.isfinite(value) and value > 0 else default


@dataclass(frozen=True)
class Settings:
    """Central configuration for the FastAPI application."""

    app_name: str = field(
        default_factory=lambda: os.getenv("APP_NAME", "Dictionnaire & Traducteur API")
    )
    app_version: str = field(default_factory=lambda: os.getenv("APP_VERSION", "0.1.0"))
    environment: str = field(default_factory=lambda: os.getenv("APP_ENV", "development"))
    api_prefix: str = field(default_factory=lambda: os.getenv("API_PREFIX", "/api/v1"))
    cors_origins: list[str] = field(
        default_factory=lambda: _parse_csv_env(
            "CORS_ORIGINS",
            [
                "http://localhost:5173",
                "http://127.0.0.1:5173",
                "https://wg9bpxbq-5173.uks1.devtunnels.ms",
            ],
        )
    )
    dictionary_api_base_url: str = field(
        default_factory=lambda: os.getenv(
            "DICTIONARY_API_BASE_URL", "https://freedictionaryapi.com/api/v1"
        ).rstrip("/")
    )
    dictionary_api_timeout_seconds: float = field(
        default_factory=lambda: _parse_float_env("DICTIONARY_API_TIMEOUT_SECONDS", 10.0)
    )
    translator_api_base_url: str = field(
        default_factory=lambda: os.getenv(
            "TRANSLATOR_API_BASE_URL", "http://127.0.0.1:5000"
        ).rstrip("/")
    )
    translator_api_key: str | None = field(
        default_factory=lambda: os.getenv("TRANSLATOR_API_KEY", "").strip() or None
    )
    translator_api_timeout_seconds: float = field(
        default_factory=lambda: _parse_float_env("TRANSLATOR_API_TIMEOUT_SECONDS", 30.0)
    )


@lru_cache
def get_settings() -> Settings:
    """Return a cached Settings instance."""
    return Settings()

