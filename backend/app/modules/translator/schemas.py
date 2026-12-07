"""Pydantic request and response schemas for the translator module."""

from pydantic import BaseModel, Field


class TranslatorLanguageInfo(BaseModel):
    """Supported translation language and its verified target language codes."""

    code: str
    name: str
    native_name: str
    targets: list[str] = Field(default_factory=list)
    verified: bool = True


class TranslatorLanguagesResponse(BaseModel):
    """Response payload listing verified translation languages and pairs."""

    languages: list[TranslatorLanguageInfo]
    auto_detect_supported: bool = True


class TranslateRequest(BaseModel):
    """Request payload for text translation."""

    text: str
    source_language: str = Field(
        default="auto",
        description="Source language code ('fr', 'en', 'ar', 'es') or 'auto'.",
    )
    target_language: str = Field(
        description="Target language code ('fr', 'en', 'ar', 'es').",
    )


class DetectedLanguageInfo(BaseModel):
    """Detected language candidate with optional confidence score."""

    language: str
    confidence: float | None = None


class TranslateResponse(BaseModel):
    """Normalized translation response payload."""

    original_text: str
    translated_text: str
    source_language: str
    target_language: str
    detected_language: DetectedLanguageInfo | None = None


class DetectRequest(BaseModel):
    """Request payload for language detection."""

    text: str


class DetectResponse(BaseModel):
    """Normalized language detection response payload."""

    text: str
    detected_language: str
    confidence: float | None = None
    candidates: list[DetectedLanguageInfo] = Field(default_factory=list)
