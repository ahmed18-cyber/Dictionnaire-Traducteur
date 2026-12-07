"""Domain exceptions for the translator module."""


class TranslatorError(Exception):
    """Base exception for translator operations."""

    def __init__(self, status_code: int, error_code: str, message: str) -> None:
        super().__init__(message)
        self.status_code = status_code
        self.error_code = error_code
        self.message = message


class InvalidTextError(TranslatorError):
    """Raised when input text is empty, too long, or malformed."""

    def __init__(self, message: str) -> None:
        super().__init__(
            status_code=400,
            error_code="invalid_text",
            message=message,
        )


class UnsupportedLanguageError(TranslatorError):
    """Raised when a requested language code is not supported."""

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


class UnsupportedLanguagePairError(TranslatorError):
    """Raised when a requested source-to-target translation pair is not supported."""

    def __init__(self, message: str) -> None:
        super().__init__(
            status_code=400,
            error_code="unsupported_language_pair",
            message=message,
        )


class LanguageDetectionError(TranslatorError):
    """Raised when the source language cannot be determined from the text."""

    def __init__(self, message: str = "Could not detect the language of the provided text.") -> None:
        super().__init__(
            status_code=422,
            error_code="language_detection_failed",
            message=message,
        )


class TranslatorTimeoutError(TranslatorError):
    """Raised when the translation provider times out."""

    def __init__(self) -> None:
        super().__init__(
            status_code=504,
            error_code="provider_timeout",
            message="The translation provider did not respond in time.",
        )


class TranslatorUnavailableError(TranslatorError):
    """Raised when the translation provider cannot be reached."""

    def __init__(self) -> None:
        super().__init__(
            status_code=503,
            error_code="provider_unavailable",
            message="The translation provider is currently unavailable.",
        )


class TranslatorRateLimitError(TranslatorError):
    """Raised when the translation provider rate-limits requests."""

    def __init__(self) -> None:
        super().__init__(
            status_code=503,
            error_code="provider_rate_limited",
            message="The translation provider is temporarily rate limited. Please try again later.",
        )


class TranslatorAuthError(TranslatorError):
    """Raised when the translation provider rejects authentication credentials."""

    def __init__(self) -> None:
        super().__init__(
            status_code=502,
            error_code="provider_auth_error",
            message="The translation provider rejected authentication credentials.",
        )


class TranslatorResponseError(TranslatorError):
    """Raised when the translation provider returns an error or invalid payload."""

    def __init__(
        self, message: str = "The translation provider returned an invalid response."
    ) -> None:
        super().__init__(
            status_code=502,
            error_code="provider_error",
            message=message,
        )
