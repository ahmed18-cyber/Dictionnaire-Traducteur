"""FastAPI router for dictionary endpoints."""

from fastapi import APIRouter, Depends, HTTPException, Query

from app.core.config import get_settings
from app.modules.dictionary.client import FreeDictionaryClient
from app.modules.dictionary.exceptions import DictionaryError
from app.modules.dictionary.schemas import (
    DictionaryLookupResponse,
    SupportedLanguagesResponse,
)
from app.modules.dictionary.service import DictionaryService

router = APIRouter()


def get_dictionary_service() -> DictionaryService:
    """Provide a DictionaryService configured from application settings."""
    settings = get_settings()
    client = FreeDictionaryClient(
        base_url=settings.dictionary_api_base_url,
        timeout_seconds=settings.dictionary_api_timeout_seconds,
    )
    return DictionaryService(client=client)


def _raise_http_error(exc: DictionaryError) -> HTTPException:
    return HTTPException(
        status_code=exc.status_code,
        detail={
            "code": exc.error_code,
            "message": exc.message,
        },
    )


@router.get(
    "/languages",
    response_model=SupportedLanguagesResponse,
    summary="List supported dictionary languages",
)
async def list_supported_languages(
    service: DictionaryService = Depends(get_dictionary_service),
) -> SupportedLanguagesResponse:
    """Return the dictionary languages verified against FreeDictionaryAPI."""
    try:
        return await service.get_supported_languages()
    except DictionaryError as exc:
        raise _raise_http_error(exc) from exc


@router.get(
    "/{language}/{word}",
    response_model=DictionaryLookupResponse,
    summary="Look up a word in the dictionary",
)
async def lookup_dictionary_word(
    language: str,
    word: str,
    include_translations: bool = Query(
        default=True,
        description="Whether to request sense-level translations from the provider.",
    ),
    service: DictionaryService = Depends(get_dictionary_service),
) -> DictionaryLookupResponse:
    """Look up definitions, examples, forms, pronunciations, and translations for a word."""
    try:
        return await service.lookup_word(
            language=language,
            word=word,
            include_translations=include_translations,
        )
    except DictionaryError as exc:
        raise _raise_http_error(exc) from exc
