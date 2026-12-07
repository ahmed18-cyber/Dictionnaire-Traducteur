"""Pydantic schemas for normalized dictionary responses."""

from pydantic import BaseModel, Field


class AttributionInfo(BaseModel):
    """Source and licensing attribution required for Wiktionary-derived content."""

    provider: str = "FreeDictionaryAPI.com"
    provider_url: str = "https://freedictionaryapi.com"
    source_name: str = "Wiktionary"
    source_url: str | None = None
    license_name: str = "CC BY-SA 4.0"
    license_url: str = "https://creativecommons.org/licenses/by-sa/4.0/"
    attribution_text: str


class LanguageInfo(BaseModel):
    """Supported dictionary language metadata."""

    code: str
    name: str
    native_name: str
    word_count: int | None = None
    verified: bool = True


class SupportedLanguagesResponse(BaseModel):
    """Response payload for supported dictionary languages."""

    languages: list[LanguageInfo]
    attribution: AttributionInfo


class PronunciationItem(BaseModel):
    """Phonetic pronunciation representation."""

    type: str | None = None
    text: str
    tags: list[str] = Field(default_factory=list)


class WordFormItem(BaseModel):
    """Inflected or alternative word form."""

    word: str
    tags: list[str] = Field(default_factory=list)


class QuoteItem(BaseModel):
    """Literary or usage quote illustrating a sense."""

    text: str
    reference: str | None = None


class TranslationItem(BaseModel):
    """Word translation provided within a dictionary sense."""

    language_code: str
    language_name: str
    word: str


class SenseItem(BaseModel):
    """Specific meaning of a word with examples, relations, and optional subsenses."""

    definition: str
    tags: list[str] = Field(default_factory=list)
    examples: list[str] = Field(default_factory=list)
    quotes: list[QuoteItem] = Field(default_factory=list)
    synonyms: list[str] = Field(default_factory=list)
    antonyms: list[str] = Field(default_factory=list)
    translations: list[TranslationItem] = Field(default_factory=list)
    subsenses: list["SenseItem"] = Field(default_factory=list)


SenseItem.model_rebuild()


class DictionaryEntryItem(BaseModel):
    """Dictionary entry grouped by part of speech."""

    language_code: str
    language_name: str
    part_of_speech: str | None = None
    pronunciations: list[PronunciationItem] = Field(default_factory=list)
    forms: list[WordFormItem] = Field(default_factory=list)
    senses: list[SenseItem] = Field(default_factory=list)
    synonyms: list[str] = Field(default_factory=list)
    antonyms: list[str] = Field(default_factory=list)


class DictionaryLookupResponse(BaseModel):
    """Normalized dictionary lookup payload returned to clients."""

    word: str
    language: LanguageInfo
    entries: list[DictionaryEntryItem]
    attribution: AttributionInfo
