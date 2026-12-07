"""Domain exceptions for the dictionary module."""


class DictionaryError(Exception):
    """Base exception for dictionary operations."""

    def __init__(self, status_code: int, error_code: str, message: str) -> None:
        super().__init__(message)
        self.status_code = status_code
        self.error_code = error_code
        self.message = message


class UnsupportedLanguageError(DictionaryError):
    """Raised when the requested language code is not supported."""

    def __init__(self, language: str, supported_languages: tuple[str, ...]) -> None:
        supported_list = ", ".join(supported_languages)
        super().__init__(
            status_code=400,
            error_code="unsupported_language",
            message=(
                f"Unsupported language code '{language}'. "
                f"Supported languages are: {supported_list}."
            ),
        )


class InvalidWordError(DictionaryError):
    """Raised when the requested word input fails validation."""

    def __init__(self, message: str) -> None:
        super().__init__(
            status_code=400,
            error_code="invalid_word",
            message=message,
        )


class WordNotFoundError(DictionaryError):
    """Raised when no dictionary entries are found for the requested word."""

    def __init__(self, word: str, language: str) -> None:
        super().__init__(
            status_code=404,
            error_code="word_not_found",
            message=f"No dictionary entries found for '{word}' in language '{language}'.",
        )


class ProviderTimeoutError(DictionaryError):
    """Raised when the external dictionary provider times out."""

    def __init__(self) -> None:
        super().__init__(
            status_code=504,
            error_code="provider_timeout",
            message="The dictionary provider did not respond in time.",
        )


class ProviderUnavailableError(DictionaryError):
    """Raised when the external dictionary provider cannot be reached."""

    def __init__(self) -> None:
        super().__init__(
            status_code=503,
            error_code="provider_unavailable",
            message="The dictionary provider is currently unavailable.",
        )


class ProviderRateLimitError(DictionaryError):
    """Raised when the external dictionary provider rejects requests due to rate limits."""

    def __init__(self) -> None:
        super().__init__(
            status_code=503,
            error_code="provider_rate_limited",
            message="The dictionary provider is temporarily rate limited. Please try again later.",
        )


class ProviderResponseError(DictionaryError):
    """Raised when the external dictionary provider returns an unexpected error or payload."""

    def __init__(self, message: str = "The dictionary provider returned an invalid response.") -> None:
        super().__init__(
            status_code=502,
            error_code="provider_error",
            message=message,
        )
