"""Business logic, validation, and normalization for the translator module."""

from dataclasses import dataclass
import math
from typing import Any

from app.modules.translator.client import LibreTranslateClient
from app.modules.translator.exceptions import (
    InvalidTextError,
    LanguageDetectionError,
    TranslatorResponseError,
    UnsupportedLanguageError,
    UnsupportedLanguagePairError,
)
from app.modules.translator.schemas import (
    DetectedLanguageInfo,
    DetectRequest,
    DetectResponse,
    TranslateRequest,
    TranslateResponse,
    TranslatorLanguageInfo,
    TranslatorLanguagesResponse,
)

MAX_TEXT_LENGTH = 5000


@dataclass(frozen=True)
class _TargetLanguageSpec:
    code: str
    default_name: str
    native_name: str


TARGET_LANGUAGES: tuple[_TargetLanguageSpec, ...] = (
    _TargetLanguageSpec(code="fr", default_name="French", native_name="Français"),
    _TargetLanguageSpec(code="en", default_name="English", native_name="English"),
    _TargetLanguageSpec(code="ar", default_name="Arabic", native_name="العربية"),
    _TargetLanguageSpec(code="es", default_name="Spanish", native_name="Español"),
)

_TARGET_LANGUAGE_MAP: dict[str, _TargetLanguageSpec] = {
    item.code: item for item in TARGET_LANGUAGES
}
SUPPORTED_LANGUAGE_CODES: tuple[str, ...] = tuple(item.code for item in TARGET_LANGUAGES)


def _parse_confidence(raw_value: Any) -> float | None:
    if isinstance(raw_value, bool) or not isinstance(raw_value, (int, float)):
        return None
    value = float(raw_value)
    return value if math.isfinite(value) else None


def _parse_detected_language(raw_value: Any) -> DetectedLanguageInfo | None:
    candidate = raw_value
    if isinstance(raw_value, list):
        candidate = raw_value[0] if raw_value else None
    if not isinstance(candidate, dict):
        return None
    code = candidate.get("language")
    if not isinstance(code, str) or not code.strip():
        return None
    return DetectedLanguageInfo(
        language=code.strip().lower(),
        confidence=_parse_confidence(candidate.get("confidence")),
    )


class TranslatorService:
    """Coordinates translation validation, provider verification, and normalization."""

    def __init__(self, client: LibreTranslateClient) -> None:
        self.client = client

    @staticmethod
    def validate_text(text: str) -> str:
        cleaned = text.strip()
        if not cleaned:
            raise InvalidTextError("Input text must not be empty.")
        if len(cleaned) > MAX_TEXT_LENGTH:
            raise InvalidTextError(
                f"Input text must not exceed {MAX_TEXT_LENGTH} characters."
            )
        if any((ord(ch) < 32 and ch not in "\n\r\t") or ord(ch) == 127 for ch in cleaned):
            raise InvalidTextError("Input text contains invalid control characters.")
        return cleaned

    @staticmethod
    def validate_target_language(language: str) -> _TargetLanguageSpec:
        normalized = language.strip().lower()
        spec = _TARGET_LANGUAGE_MAP.get(normalized)
        if spec is None:
            raise UnsupportedLanguageError(
                language=language,
                supported_languages=SUPPORTED_LANGUAGE_CODES,
            )
        return spec

    @staticmethod
    def validate_source_language(language: str) -> str:
        normalized = language.strip().lower()
        if normalized == "auto":
            return "auto"
        if normalized not in _TARGET_LANGUAGE_MAP:
            raise UnsupportedLanguageError(
                language=language,
                supported_languages=SUPPORTED_LANGUAGE_CODES,
            )
        return normalized

    async def get_supported_languages(self) -> TranslatorLanguagesResponse:
        """Return target languages and translation pairs verified against the provider."""
        provider_languages = await self.client.fetch_languages()

        provider_by_code: dict[str, dict[str, Any]] = {}
        for item in provider_languages:
            code = item.get("code")
            if isinstance(code, str) and code.strip():
                provider_by_code[code.strip().lower()] = item

        verified_codes = {
            spec.code for spec in TARGET_LANGUAGES if spec.code in provider_by_code
        }

        languages: list[TranslatorLanguageInfo] = []
        for spec in TARGET_LANGUAGES:
            provider_item = provider_by_code.get(spec.code)
            if provider_item is None:
                continue

            raw_targets = provider_item.get("targets")
            target_set: set[str] = set()
            if isinstance(raw_targets, list):
                for target_code in raw_targets:
                    if isinstance(target_code, str):
                        normalized_target = target_code.strip().lower()
                        if normalized_target in verified_codes and normalized_target != spec.code:
                            target_set.add(normalized_target)

            ordered_targets = [code for code in SUPPORTED_LANGUAGE_CODES if code in target_set]
            raw_name = provider_item.get("name")
            name = (
                raw_name.strip()
                if isinstance(raw_name, str) and raw_name.strip()
                else spec.default_name
            )
            languages.append(
                TranslatorLanguageInfo(
                    code=spec.code,
                    name=name,
                    native_name=spec.native_name,
                    targets=ordered_targets,
                    verified=True,
                )
            )

        return TranslatorLanguagesResponse(
            languages=languages,
            auto_detect_supported=True,
        )

    async def translate(self, request: TranslateRequest) -> TranslateResponse:
        """Validate, verify pair support, translate text, and normalize response."""
        clean_text = self.validate_text(request.text)
        source_code = self.validate_source_language(request.source_language)
        target_spec = self.validate_target_language(request.target_language)

        if source_code == target_spec.code:
            raise UnsupportedLanguagePairError(
                f"Source and target languages must be different ('{source_code}')."
            )

        supported = await self.get_supported_languages()
        by_code = {item.code: item for item in supported.languages}

        if target_spec.code not in by_code:
            raise UnsupportedLanguagePairError(
                f"Target language '{target_spec.code}' is not available on the translation provider."
            )

        if source_code != "auto":
            source_info = by_code.get(source_code)
            if source_info is None or target_spec.code not in source_info.targets:
                raise UnsupportedLanguagePairError(
                    f"Translation pair '{source_code}' -> '{target_spec.code}' is not supported by the provider."
                )

        payload = await self.client.translate(
            text=clean_text,
            source=source_code,
            target=target_spec.code,
        )

        raw_translated = payload.get("translatedText")
        if not isinstance(raw_translated, str) or not raw_translated.strip():
            raise TranslatorResponseError()

        detected = _parse_detected_language(payload.get("detectedLanguage"))
        resolved_source = (
            detected.language if source_code == "auto" and detected is not None else source_code
        )

        return TranslateResponse(
            original_text=clean_text,
            translated_text=raw_translated,
            source_language=resolved_source,
            target_language=target_spec.code,
            detected_language=detected,
        )

    async def detect_language(self, request: DetectRequest) -> DetectResponse:
        """Detect the language of the provided text."""
        clean_text = self.validate_text(request.text)
        raw_detections = await self.client.detect(text=clean_text)

        candidates: list[DetectedLanguageInfo] = []
        for item in raw_detections:
            parsed = _parse_detected_language(item)
            if parsed is not None:
                candidates.append(parsed)

        if not candidates:
            raise LanguageDetectionError()

        candidates.sort(
            key=lambda item: item.confidence if item.confidence is not None else -1.0,
            reverse=True,
        )
        top = candidates[0]
        return DetectResponse(
            text=clean_text,
            detected_language=top.language,
            confidence=top.confidence,
            candidates=candidates,
        )
