"""Tests for the dictionary API module using mocked HTTP transport."""

import json
import sys
from pathlib import Path
from typing import Callable

import httpx
from fastapi.testclient import TestClient

BACKEND_DIR = Path(__file__).resolve().parents[2] / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.main import app  # noqa: E402
from app.modules.dictionary.client import FreeDictionaryClient  # noqa: E402
from app.modules.dictionary.router import get_dictionary_service  # noqa: E402
from app.modules.dictionary.service import DictionaryService  # noqa: E402

client = TestClient(app)


def _override_service(handler: Callable[[httpx.Request], httpx.Response]) -> None:
    transport = httpx.MockTransport(handler)
    mock_client = FreeDictionaryClient(
        base_url="https://freedictionaryapi.com/api/v1",
        timeout_seconds=5.0,
        transport=transport,
    )
    app.dependency_overrides[get_dictionary_service] = lambda: DictionaryService(
        client=mock_client
    )


def _clear_overrides() -> None:
    app.dependency_overrides.clear()


def test_list_supported_languages_returns_only_verified_target_languages() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.url.path == "/api/v1/languages"
        return httpx.Response(
            200,
            json=[
                {"code": "en", "name": "English", "words": 1395301},
                {"code": "la", "name": "Latin", "words": 837819},
                {"code": "es", "name": "Spanish", "words": 775381},
                {"code": "fr", "name": "French", "words": 391262},
                {"code": "de", "name": "German", "words": 353019},
            ],
        )

    _override_service(handler)
    try:
        response = client.get("/api/v1/dictionary/languages")
    finally:
        _clear_overrides()

    assert response.status_code == 200
    data = response.json()
    codes = [lang["code"] for lang in data["languages"]]
    # 'ar' omitted from mock provider response -> must not be claimed as verified
    assert codes == ["fr", "en", "es"]
    assert all(lang["verified"] is True for lang in data["languages"])
    assert data["attribution"]["source_name"] == "Wiktionary"
    assert data["attribution"]["license_name"] == "CC BY-SA 4.0"


def test_lookup_word_success_normalizes_full_payload() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.url.path == "/api/v1/entries/fr/livre"
        assert request.url.params.get("translations") == "true"
        return httpx.Response(
            200,
            json={
                "word": "livre",
                "entries": [
                    {
                        "language": {"code": "fr", "name": "French"},
                        "partOfSpeech": "noun",
                        "pronunciations": [{"type": "ipa", "text": "/livʁ/", "tags": []}],
                        "forms": [
                            {"word": "livres", "tags": ["plural"]},
                            {"word": "no-table-tags", "tags": ["table-tags"]},
                        ],
                        "senses": [
                            {
                                "definition": "book",
                                "tags": ["masculine"],
                                "examples": ["J'ai lu un livre."],
                                "quotes": [{"text": "Un livre ouvert.", "reference": "Auteur"}],
                                "synonyms": ["bouquin"],
                                "antonyms": [],
                                "translations": [
                                    {
                                        "language": {"code": "en", "name": "English"},
                                        "word": "book",
                                    }
                                ],
                                "subsenses": [
                                    {
                                        "definition": "printed volume",
                                        "tags": [],
                                        "examples": [],
                                        "quotes": [],
                                        "synonyms": [],
                                        "antonyms": [],
                                        "translations": [],
                                        "subsenses": [],
                                    }
                                ],
                            }
                        ],
                        "synonyms": ["ouvrage"],
                        "antonyms": [],
                    }
                ],
                "source": {
                    "url": "https://en.wiktionary.org/wiki/livre",
                    "license": {
                        "name": "CC BY-SA 4.0",
                        "url": "https://creativecommons.org/licenses/by-sa/4.0/",
                    },
                },
            },
        )

    _override_service(handler)
    try:
        response = client.get("/api/v1/dictionary/FR/livre")
    finally:
        _clear_overrides()

    assert response.status_code == 200
    body = response.json()
    assert body["word"] == "livre"
    assert body["language"]["code"] == "fr"
    assert len(body["entries"]) == 1

    entry = body["entries"][0]
    assert entry["part_of_speech"] == "noun"
    assert entry["pronunciations"] == [{"type": "ipa", "text": "/livʁ/", "tags": []}]
    # Internal Wiktionary table tag rows are filtered out
    assert entry["forms"] == [{"word": "livres", "tags": ["plural"]}]
    assert entry["synonyms"] == ["ouvrage"]

    sense = entry["senses"][0]
    assert sense["definition"] == "book"
    assert sense["examples"] == ["J'ai lu un livre."]
    assert sense["quotes"] == [{"text": "Un livre ouvert.", "reference": "Auteur"}]
    assert sense["synonyms"] == ["bouquin"]
    assert sense["translations"] == [
        {"language_code": "en", "language_name": "English", "word": "book"}
    ]
    assert len(sense["subsenses"]) == 1
    assert sense["subsenses"][0]["definition"] == "printed volume"

    assert body["attribution"]["source_url"] == "https://en.wiktionary.org/wiki/livre"
    assert body["attribution"]["license_name"] == "CC BY-SA 4.0"


def test_lookup_word_handles_missing_optional_fields_gracefully() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            200,
            json={
                "word": "كتاب",
                "entries": [
                    {
                        "language": {"code": "ar", "name": "Arabic"},
                        "partOfSpeech": "noun",
                        "senses": [{"definition": "book"}],
                    }
                ],
            },
        )

    _override_service(handler)
    try:
        response = client.get("/api/v1/dictionary/ar/كتاب")
    finally:
        _clear_overrides()

    assert response.status_code == 200
    body = response.json()
    assert body["word"] == "كتاب"
    assert body["language"]["code"] == "ar"
    entry = body["entries"][0]
    assert entry["pronunciations"] == []
    assert entry["forms"] == []
    assert entry["synonyms"] == []
    assert entry["antonyms"] == []
    assert entry["senses"][0]["examples"] == []
    assert entry["senses"][0]["translations"] == []
    assert body["attribution"]["source_url"] is None
    assert body["attribution"]["license_name"] == "CC BY-SA 4.0"


def test_lookup_word_rejects_invalid_language_code() -> None:
    called = False

    def handler(request: httpx.Request) -> httpx.Response:
        nonlocal called
        called = True
        return httpx.Response(200, json={})

    _override_service(handler)
    try:
        response = client.get("/api/v1/dictionary/de/haus")
    finally:
        _clear_overrides()

    assert called is False
    assert response.status_code == 400
    assert response.json()["detail"]["code"] == "unsupported_language"


def test_lookup_word_rejects_invalid_word_input() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        raise AssertionError("Provider should not be called for invalid word input")

    _override_service(handler)
    try:
        whitespace_resp = client.get("/api/v1/dictionary/en/%20%20%20")
        digits_resp = client.get("/api/v1/dictionary/en/12345")
    finally:
        _clear_overrides()

    assert whitespace_resp.status_code == 400
    assert whitespace_resp.json()["detail"]["code"] == "invalid_word"
    assert digits_resp.status_code == 400
    assert digits_resp.json()["detail"]["code"] == "invalid_word"


def test_lookup_unknown_word_when_provider_returns_empty_entries() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            200,
            json={
                "word": "nonexistentwordxyz",
                "entries": [],
                "source": {
                    "url": "https://en.wiktionary.org",
                    "license": {
                        "name": "CC BY-SA 4.0",
                        "url": "https://creativecommons.org/licenses/by-sa/4.0/",
                    },
                },
            },
        )

    _override_service(handler)
    try:
        response = client.get("/api/v1/dictionary/en/nonexistentwordxyz")
    finally:
        _clear_overrides()

    assert response.status_code == 404
    assert response.json()["detail"]["code"] == "word_not_found"


def test_lookup_unknown_word_when_provider_returns_404() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(404, json={"detail": "Not found"})

    _override_service(handler)
    try:
        response = client.get("/api/v1/dictionary/es/palabrainexistente")
    finally:
        _clear_overrides()

    assert response.status_code == 404
    assert response.json()["detail"]["code"] == "word_not_found"


def test_lookup_handles_provider_http_500_error() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(500, text="Internal Server Error")

    _override_service(handler)
    try:
        response = client.get("/api/v1/dictionary/en/book")
    finally:
        _clear_overrides()

    assert response.status_code == 502
    detail = response.json()["detail"]
    assert detail["code"] == "provider_error"
    assert "Internal Server Error" not in json.dumps(detail)


def test_lookup_handles_provider_rate_limit_429() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(429, text="Too Many Requests")

    _override_service(handler)
    try:
        response = client.get("/api/v1/dictionary/en/book")
    finally:
        _clear_overrides()

    assert response.status_code == 503
    assert response.json()["detail"]["code"] == "provider_rate_limited"


def test_lookup_handles_provider_timeout() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        raise httpx.ReadTimeout("Timed out", request=request)

    _override_service(handler)
    try:
        response = client.get("/api/v1/dictionary/en/book")
    finally:
        _clear_overrides()

    assert response.status_code == 504
    assert response.json()["detail"]["code"] == "provider_timeout"


def test_lookup_handles_provider_unavailable_connect_error() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        raise httpx.ConnectError("Connection failed", request=request)

    _override_service(handler)
    try:
        response = client.get("/api/v1/dictionary/en/book")
    finally:
        _clear_overrides()

    assert response.status_code == 503
    assert response.json()["detail"]["code"] == "provider_unavailable"


def test_languages_handles_provider_unavailable() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        raise httpx.ConnectError("Connection failed", request=request)

    _override_service(handler)
    try:
        response = client.get("/api/v1/dictionary/languages")
    finally:
        _clear_overrides()

    assert response.status_code == 503
    assert response.json()["detail"]["code"] == "provider_unavailable"


def test_lookup_handles_unexpected_non_200_status() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(204)

    _override_service(handler)
    try:
        response = client.get("/api/v1/dictionary/en/book")
    finally:
        _clear_overrides()

    assert response.status_code == 502
    assert response.json()["detail"]["code"] == "provider_error"


def test_languages_ignores_boolean_word_count() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            200,
            json=[{"code": "fr", "name": "French", "words": True}],
        )

    _override_service(handler)
    try:
        response = client.get("/api/v1/dictionary/languages")
    finally:
        _clear_overrides()

    assert response.status_code == 200
    assert response.json()["languages"][0]["word_count"] is None


def test_parse_float_env_rejects_non_finite_values(monkeypatch) -> None:
    from app.core.config import _parse_float_env

    monkeypatch.setenv("DICTIONARY_API_TIMEOUT_SECONDS", "inf")
    assert _parse_float_env("DICTIONARY_API_TIMEOUT_SECONDS", 10.0) == 10.0
    monkeypatch.setenv("DICTIONARY_API_TIMEOUT_SECONDS", "nan")
    assert _parse_float_env("DICTIONARY_API_TIMEOUT_SECONDS", 10.0) == 10.0

