"""Business logic and response normalization for the dictionary module."""

from dataclasses import dataclass
from typing import Any

from app.modules.dictionary.client import FreeDictionaryClient
from app.modules.dictionary.exceptions import InvalidWordError, UnsupportedLanguageError, WordNotFoundError
from app.modules.dictionary.schemas import (
    AttributionInfo,
    DictionaryEntryItem,
    DictionaryLookupResponse,
    LanguageInfo,
    PronunciationItem,
    QuoteItem,
    SenseItem,
    SupportedLanguagesResponse,
    TranslationItem,
    WordFormItem,
)

MAX_WORD_LENGTH = 100
_DISALLOWED_WORD_CHARS = set("/\\?#")
_INTERNAL_FORM_TAGS = {"table-tags", "inflection-template"}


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


def _as_str_list(value: Any) -> list[str]:
    if not isinstance(value, list):
        return []
    return [item.strip() for item in value if isinstance(item, str) and item.strip()]


def _build_attribution(raw_source: Any = None) -> AttributionInfo:
    source_url: str | None = None
    license_name = "CC BY-SA 4.0"
    license_url = "https://creativecommons.org/licenses/by-sa/4.0/"

    if isinstance(raw_source, dict):
        raw_url = raw_source.get("url")
        if isinstance(raw_url, str) and raw_url.strip():
            source_url = raw_url.strip()

        raw_license = raw_source.get("license")
        if isinstance(raw_license, dict):
            raw_license_name = raw_license.get("name")
            if isinstance(raw_license_name, str) and raw_license_name.strip():
                license_name = raw_license_name.strip()
            raw_license_url = raw_license.get("url")
            if isinstance(raw_license_url, str) and raw_license_url.strip():
                license_url = raw_license_url.strip()

    attribution_text = (
        f"Content sourced from Wiktionary via FreeDictionaryAPI.com ({license_name})."
    )
    if source_url:
        attribution_text = f"{attribution_text} Source: {source_url}"

    return AttributionInfo(
        source_url=source_url,
        license_name=license_name,
        license_url=license_url,
        attribution_text=attribution_text,
    )


def _normalize_pronunciations(raw_items: Any) -> list[PronunciationItem]:
    if not isinstance(raw_items, list):
        return []
    results: list[PronunciationItem] = []
    for item in raw_items:
        if not isinstance(item, dict):
            continue
        text = item.get("text")
        if not isinstance(text, str) or not text.strip():
            continue
        pron_type = item.get("type")
        results.append(
            PronunciationItem(
                type=pron_type.strip() if isinstance(pron_type, str) and pron_type.strip() else None,
                text=text.strip(),
                tags=_as_str_list(item.get("tags")),
            )
        )
    return results


def _normalize_forms(raw_items: Any) -> list[WordFormItem]:
    if not isinstance(raw_items, list):
        return []
    results: list[WordFormItem] = []
    for item in raw_items:
        if not isinstance(item, dict):
            continue
        word = item.get("word")
        if not isinstance(word, str) or not word.strip():
            continue
        tags = _as_str_list(item.get("tags"))
        if any(tag in _INTERNAL_FORM_TAGS for tag in tags):
            continue
        results.append(WordFormItem(word=word.strip(), tags=tags))
    return results


def _normalize_quotes(raw_items: Any) -> list[QuoteItem]:
    if not isinstance(raw_items, list):
        return []
    results: list[QuoteItem] = []
    for item in raw_items:
        if not isinstance(item, dict):
            continue
        text = item.get("text")
        if not isinstance(text, str) or not text.strip():
            continue
        reference = item.get("reference")
        results.append(
            QuoteItem(
                text=text.strip(),
                reference=reference.strip() if isinstance(reference, str) and reference.strip() else None,
            )
        )
    return results


def _normalize_translations(raw_items: Any) -> list[TranslationItem]:
    if not isinstance(raw_items, list):
        return []
    results: list[TranslationItem] = []
    for item in raw_items:
        if not isinstance(item, dict):
            continue
        word = item.get("word")
        lang = item.get("language")
        if not isinstance(word, str) or not word.strip() or not isinstance(lang, dict):
            continue
        lang_code = lang.get("code")
        lang_name = lang.get("name")
        if not isinstance(lang_code, str) or not lang_code.strip():
            continue
        results.append(
            TranslationItem(
                language_code=lang_code.strip(),
                language_name=(
                    lang_name.strip()
                    if isinstance(lang_name, str) and lang_name.strip()
                    else lang_code.strip()
                ),
                word=word.strip(),
            )
        )
    return results


def _normalize_senses(raw_items: Any) -> list[SenseItem]:
    if not isinstance(raw_items, list):
        return []
    results: list[SenseItem] = []
    for item in raw_items:
        if not isinstance(item, dict):
            continue
        definition = item.get("definition")
        if not isinstance(definition, str) or not definition.strip():
            continue
        results.append(
            SenseItem(
                definition=definition.strip(),
                tags=_as_str_list(item.get("tags")),
                examples=_as_str_list(item.get("examples")),
                quotes=_normalize_quotes(item.get("quotes")),
                synonyms=_as_str_list(item.get("synonyms")),
                antonyms=_as_str_list(item.get("antonyms")),
                translations=_normalize_translations(item.get("translations")),
                subsenses=_normalize_senses(item.get("subsenses")),
            )
        )
    return results


def _normalize_entry(
    raw_entry: dict[str, Any],
    fallback_language: _TargetLanguageSpec,
) -> DictionaryEntryItem:
    raw_lang = raw_entry.get("language")
    lang_code = fallback_language.code
    lang_name = fallback_language.default_name
    if isinstance(raw_lang, dict):
        if isinstance(raw_lang.get("code"), str) and raw_lang["code"].strip():
            lang_code = raw_lang["code"].strip()
        if isinstance(raw_lang.get("name"), str) and raw_lang["name"].strip():
            lang_name = raw_lang["name"].strip()

    raw_pos = raw_entry.get("partOfSpeech")
    part_of_speech = raw_pos.strip() if isinstance(raw_pos, str) and raw_pos.strip() else None

    return DictionaryEntryItem(
        language_code=lang_code,
        language_name=lang_name,
        part_of_speech=part_of_speech,
        pronunciations=_normalize_pronunciations(raw_entry.get("pronunciations")),
        forms=_normalize_forms(raw_entry.get("forms")),
        senses=_normalize_senses(raw_entry.get("senses")),
        synonyms=_as_str_list(raw_entry.get("synonyms")),
        antonyms=_as_str_list(raw_entry.get("antonyms")),
    )


class DictionaryService:
    """Coordinates validation, provider calls, and response normalization."""

    def __init__(self, client: FreeDictionaryClient) -> None:
        self.client = client

    @staticmethod
    def validate_language(language: str) -> _TargetLanguageSpec:
        normalized = language.strip().lower()
        spec = _TARGET_LANGUAGE_MAP.get(normalized)
        if spec is None:
            raise UnsupportedLanguageError(
                language=language,
                supported_languages=SUPPORTED_LANGUAGE_CODES,
            )
        return spec

    @staticmethod
    def validate_word(word: str) -> str:
        normalized = word.strip()
        if not normalized:
            raise InvalidWordError("The word parameter must not be empty.")
        if len(normalized) > MAX_WORD_LENGTH:
            raise InvalidWordError(
                f"The word parameter must not exceed {MAX_WORD_LENGTH} characters."
            )
        if any(ord(ch) < 32 or ord(ch) == 127 or ch in _DISALLOWED_WORD_CHARS for ch in normalized):
            raise InvalidWordError("The word parameter contains invalid characters.")
        if not any(ch.isalpha() for ch in normalized):
            raise InvalidWordError("The word parameter must contain at least one letter.")
        return normalized

    async def get_supported_languages(self) -> SupportedLanguagesResponse:
        """Return target project languages verified against the provider."""
        provider_languages = await self.client.fetch_languages()
        by_code: dict[str, dict[str, Any]] = {}
        for item in provider_languages:
            code = item.get("code")
            if isinstance(code, str) and code.strip():
                by_code[code.strip().lower()] = item

        verified_languages: list[LanguageInfo] = []
        for spec in TARGET_LANGUAGES:
            provider_item = by_code.get(spec.code)
            if provider_item is None:
                continue
            raw_words = provider_item.get("words")
            word_count = (
                raw_words
                if not isinstance(raw_words, bool) and isinstance(raw_words, int) and raw_words >= 0
                else None
            )
            raw_name = provider_item.get("name")
            name = (
                raw_name.strip()
                if isinstance(raw_name, str) and raw_name.strip()
                else spec.default_name
            )
            verified_languages.append(
                LanguageInfo(
                    code=spec.code,
                    name=name,
                    native_name=spec.native_name,
                    word_count=word_count,
                    verified=True,
                )
            )

        return SupportedLanguagesResponse(
            languages=verified_languages,
            attribution=_build_attribution(),
        )

    async def lookup_word(
        self,
        language: str,
        word: str,
        *,
        include_translations: bool = True,
    ) -> DictionaryLookupResponse:
        """Look up and normalize dictionary entries for a word in a supported language."""
        lang_spec = self.validate_language(language)
        clean_word = self.validate_word(word)

        payload = await self.client.fetch_entries(
            language=lang_spec.code,
            word=clean_word,
            include_translations=include_translations,
        )

        raw_entries = payload.get("entries")
        if not isinstance(raw_entries, list):
            raise WordNotFoundError(word=clean_word, language=lang_spec.code)

        normalized_entries = [
            _normalize_entry(entry, lang_spec)
            for entry in raw_entries
            if isinstance(entry, dict)
        ]
        if not normalized_entries:
            raise WordNotFoundError(word=clean_word, language=lang_spec.code)

        resolved_word = payload.get("word")
        output_word = (
            resolved_word.strip()
            if isinstance(resolved_word, str) and resolved_word.strip()
            else clean_word
        )

        return DictionaryLookupResponse(
            word=output_word,
            language=LanguageInfo(
                code=lang_spec.code,
                name=lang_spec.default_name,
                native_name=lang_spec.native_name,
                verified=True,
            ),
            entries=normalized_entries,
            attribution=_build_attribution(payload.get("source")),
        )
