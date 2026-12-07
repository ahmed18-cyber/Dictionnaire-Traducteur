"""FastAPI router for translator endpoints."""

from fastapi import APIRouter, Depends, HTTPException

from app.core.config import get_settings
from app.modules.translator.client import LibreTranslateClient
from app.modules.translator.exceptions import TranslatorError
from app.modules.translator.schemas import (
    DetectRequest,
    DetectResponse,
    TranslateRequest,
    TranslateResponse,
    TranslatorLanguagesResponse,
)
from app.modules.translator.service import TranslatorService

router = APIRouter()


def get_translator_service() -> TranslatorService:
    """Provide a TranslatorService configured from application settings."""
    settings = get_settings()
    client = LibreTranslateClient(
        base_url=settings.translator_api_base_url,
        api_key=settings.translator_api_key,
        timeout_seconds=settings.translator_api_timeout_seconds,
    )
    return TranslatorService(client=client)


def _to_http_exception(exc: TranslatorError) -> HTTPException:
    return HTTPException(
        status_code=exc.status_code,
        detail={
            "code": exc.error_code,
            "message": exc.message,
        },
    )


@router.get(
    "/languages",
    response_model=TranslatorLanguagesResponse,
    summary="List supported translation languages and pairs",
)
async def list_translator_languages(
    service: TranslatorService = Depends(get_translator_service),
) -> TranslatorLanguagesResponse:
    """Return target languages and directed pairs verified against the provider."""
    try:
        return await service.get_supported_languages()
    except TranslatorError as exc:
        raise _to_http_exception(exc) from exc


@router.post(
    "/translate",
    response_model=TranslateResponse,
    summary="Translate text between supported languages",
)
async def translate_text(
    payload: TranslateRequest,
    service: TranslatorService = Depends(get_translator_service),
) -> TranslateResponse:
    """Translate text with optional automatic source language detection."""
    try:
        return await service.translate(payload)
    except TranslatorError as exc:
        raise _to_http_exception(exc) from exc


@router.post(
    "/detect",
    response_model=DetectResponse,
    summary="Detect the language of a text",
)
async def detect_text_language(
    payload: DetectRequest,
    service: TranslatorService = Depends(get_translator_service),
) -> DetectResponse:
    """Detect the language of the submitted text."""
    try:
        return await service.detect_language(payload)
    except TranslatorError as exc:
        raise _to_http_exception(exc) from exc
