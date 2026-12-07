"""FastAPI application factory and ASGI entry point."""

import asyncio
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.router import api_router
from app.api.routes.health import router as health_router
from app.core.config import get_settings
from app.modules.translator.client import LibreTranslateClient

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def warmup_translator():
    """Perform a dummy translation request to warm up LibreTranslate models."""
    settings = get_settings()
    client = LibreTranslateClient(
        base_url=settings.translator_api_base_url,
        api_key=settings.translator_api_key,
        timeout_seconds=settings.translator_api_timeout_seconds,
    )
    try:
        logger.info("Starting translator warm-up...")
        await client.translate(text="warmup", source="en", target="fr")
        logger.info("Translator warm-up completed successfully.")
    except Exception as exc:
        logger.warning("Translator warm-up failed: %s. Application will continue to start.", exc)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage application lifespan events."""
    # Create a background task for warm-up
    asyncio.create_task(warmup_translator())
    yield


def create_app() -> FastAPI:
    """Create and configure the FastAPI application instance."""
    settings = get_settings()

    application = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        lifespan=lifespan,
    )

    application.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    application.include_router(health_router)
    application.include_router(api_router, prefix=settings.api_prefix)

    return application


app = create_app()

