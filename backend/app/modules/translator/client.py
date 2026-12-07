"""Async HTTP client for LibreTranslate."""

from typing import Any

import httpx

from app.modules.translator.exceptions import (
    TranslatorAuthError,
    TranslatorRateLimitError,
    TranslatorResponseError,
    TranslatorTimeoutError,
    TranslatorUnavailableError,
)


class LibreTranslateClient:
    """Async HTTP client encapsulating calls to a LibreTranslate instance."""

    def __init__(
        self,
        base_url: str,
        api_key: str | None = None,
        timeout_seconds: float = 15.0,
        transport: httpx.AsyncBaseTransport | None = None,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.timeout = httpx.Timeout(timeout_seconds)
        self.transport = transport

    async def _request_json(
        self,
        method: str,
        path: str,
        json_body: dict[str, Any] | None = None,
    ) -> Any:
        url = f"{self.base_url}{path}"
        payload_body = dict(json_body) if json_body is not None else None
        if payload_body is not None and self.api_key:
            payload_body["api_key"] = self.api_key

        try:
            async with httpx.AsyncClient(
                timeout=self.timeout,
                transport=self.transport,
                follow_redirects=True,
            ) as client:
                response = await client.request(method, url, json=payload_body)
        except httpx.TimeoutException as exc:
            raise TranslatorTimeoutError() from exc
        except httpx.RequestError as exc:
            raise TranslatorUnavailableError() from exc

        if response.status_code in (401, 403):
            raise TranslatorAuthError()
        if response.status_code == 429:
            raise TranslatorRateLimitError()
        if response.status_code >= 500:
            raise TranslatorResponseError("The translation provider experienced an upstream error.")
        if response.status_code >= 400:
            raise TranslatorResponseError("The translation provider rejected the request.")
        if response.status_code != 200:
            raise TranslatorResponseError(
                "The translation provider returned an unexpected status code."
            )

        try:
            return response.json()
        except ValueError as exc:
            raise TranslatorResponseError() from exc

    async def fetch_languages(self) -> list[dict[str, Any]]:
        """Fetch supported languages and target pairs from LibreTranslate."""
        payload = await self._request_json("GET", "/languages")
        if not isinstance(payload, list):
            raise TranslatorResponseError()
        return [item for item in payload if isinstance(item, dict)]

    async def translate(self, *, text: str, source: str, target: str) -> dict[str, Any]:
        """Request translation from LibreTranslate."""
        payload = await self._request_json(
            "POST",
            "/translate",
            json_body={
                "q": text,
                "source": source,
                "target": target,
                "format": "text",
            },
        )
        if not isinstance(payload, dict):
            raise TranslatorResponseError()
        return payload

    async def detect(self, *, text: str) -> list[dict[str, Any]]:
        """Request language detection from LibreTranslate."""
        payload = await self._request_json(
            "POST",
            "/detect",
            json_body={"q": text},
        )
        if not isinstance(payload, list):
            raise TranslatorResponseError()
        return [item for item in payload if isinstance(item, dict)]
