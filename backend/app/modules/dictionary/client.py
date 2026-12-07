"""HTTP client for FreeDictionaryAPI.com v1."""

from typing import Any
from urllib.parse import quote

import httpx

from app.modules.dictionary.exceptions import (
    ProviderRateLimitError,
    ProviderResponseError,
    ProviderTimeoutError,
    ProviderUnavailableError,
    WordNotFoundError,
)


class FreeDictionaryClient:
    """Async client encapsulating calls to FreeDictionaryAPI.com."""

    def __init__(
        self,
        base_url: str,
        timeout_seconds: float = 10.0,
        transport: httpx.AsyncBaseTransport | None = None,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = httpx.Timeout(timeout_seconds)
        self.transport = transport

    async def _request_json(
        self,
        path: str,
        params: dict[str, str] | None = None,
    ) -> Any:
        url = f"{self.base_url}{path}"
        try:
            async with httpx.AsyncClient(
                timeout=self.timeout,
                transport=self.transport,
                follow_redirects=True,
            ) as client:
                response = await client.get(url, params=params)
        except httpx.TimeoutException as exc:
            raise ProviderTimeoutError() from exc
        except httpx.RequestError as exc:
            raise ProviderUnavailableError() from exc

        if response.status_code == 404:
            return None
        if response.status_code == 429:
            raise ProviderRateLimitError()
        if response.status_code >= 500:
            raise ProviderResponseError("The dictionary provider experienced an upstream error.")
        if response.status_code >= 400:
            raise ProviderResponseError("The dictionary provider rejected the lookup request.")
        if response.status_code != 200:
            raise ProviderResponseError(
                "The dictionary provider returned an unexpected status code."
            )

        try:
            return response.json()
        except ValueError as exc:
            raise ProviderResponseError() from exc

    async def fetch_languages(self) -> list[dict[str, Any]]:
        """Fetch supported languages reported by FreeDictionaryAPI."""
        payload = await self._request_json("/languages")
        if not isinstance(payload, list):
            raise ProviderResponseError()
        return [item for item in payload if isinstance(item, dict)]

    async def fetch_entries(
        self,
        language: str,
        word: str,
        *,
        include_translations: bool = True,
    ) -> dict[str, Any]:
        """Fetch dictionary entries for a word in a given language."""
        encoded_language = quote(language, safe="")
        encoded_word = quote(word, safe="")
        params = {"translations": "true" if include_translations else "false"}

        payload = await self._request_json(
            f"/entries/{encoded_language}/{encoded_word}",
            params=params,
        )
        if payload is None:
            raise WordNotFoundError(word=word, language=language)
        if not isinstance(payload, dict):
            raise ProviderResponseError()
        return payload
