"""Tests for the translator API module using mocked HTTP transport."""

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
from app.modules.translator.client import LibreTranslateClient  # noqa: E402
from app.modules.translator.router import get_translator_service  # noqa: E402
from app.modules.translator.service import TranslatorService  # noqa: E402

client = TestClient(app)

SAMPLE_LANGUAGES = [
    {"code": "en", "name": "English", "targets": ["ar", "de", "en", "es", "fr"]},
    {"code": "fr", "name": "French", "targets": ["ar", "en", "es", "fr"]},
    {"code": "es", "name": "Spanish", "targets": ["ar", "en", "es", "fr"]},
    {"code": "ar", "name": "Arabic", "targets": ["ar", "en", "es", "fr"]},
    {"code": "de", "name": "German", "targets": ["en", "fr"]},
]


def _override_service(
    handler: Callable[[httpx.Request], httpx.Response],
    *,
    api_key: str | None = None,
) -> None:
    transport = httpx.MockTransport(handler)
    mock_client = LibreTranslateClient(
        base_url="http://127.0.0.1:5000",
        api_key=api_key,
        timeout_seconds=5.0,
        transport=transport,
    )
    app.dependency_overrides[get_translator_service] = lambda: TranslatorService(
        client=mock_client
    )


def _clear_overrides() -> None:
    app.dependency_overrides.clear()


def test_list_translator_languages_filters_verified_targets() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.method == "GET"
        assert request.url.path == "/languages"
        return httpx.Response(200, json=SAMPLE_LANGUAGES)

    _override_service(handler)
    try:
        response = client.get("/api/v1/translator/languages")
    finally:
        _clear_overrides()

    assert response.status_code == 200
    data = response.json()
    assert data["auto_detect_supported"] is True
    codes = [item["code"] for item in data["languages"]]
    assert codes == ["fr", "en", "ar", "es"]
    by_code = {item["code"]: item for item in data["languages"]}
    assert by_code["en"]["targets"] == ["fr", "ar", "es"]
    assert by_code["fr"]["targets"] == ["en", "ar", "es"]
    assert "de" not in by_code["en"]["targets"]


def test_translate_success_explicit_pair_and_api_key_forwarded() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        if request.url.path == "/languages":
            return httpx.Response(200, json=SAMPLE_LANGUAGES)
        assert request.method == "POST"
        assert request.url.path == "/translate"
        payload = json.loads(request.content.decode("utf-8"))
        assert payload["q"] == "Bonjour tout le monde"
        assert payload["source"] == "fr"
        assert payload["target"] == "en"
        assert payload["api_key"] == "secret-demo-key"
        return httpx.Response(200, json={"translatedText": "Hello everyone"})

    _override_service(handler, api_key="secret-demo-key")
    try:
        response = client.post(
            "/api/v1/translator/translate",
            json={
                "text": "  Bonjour tout le monde  ",
                "source_language": "FR",
                "target_language": "EN",
            },
        )
    finally:
        _clear_overrides()

    assert response.status_code == 200
    assert response.json() == {
        "original_text": "Bonjour tout le monde",
        "translated_text": "Hello everyone",
        "source_language": "fr",
        "target_language": "en",
        "detected_language": None,
    }


def test_translate_success_with_auto_detection() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        if request.url.path == "/languages":
            return httpx.Response(200, json=SAMPLE_LANGUAGES)
        payload = json.loads(request.content.decode("utf-8"))
        assert payload["source"] == "auto"
        assert payload["target"] == "ar"
        return httpx.Response(
            200,
            json={
                "translatedText": "مرحبا بالعالم",
                "detectedLanguage": {"language": "en", "confidence": 96.5},
            },
        )

    _override_service(handler)
    try:
        response = client.post(
            "/api/v1/translator/translate",
            json={
                "text": "Hello world",
                "source_language": "auto",
                "target_language": "ar",
            },
        )
    finally:
        _clear_overrides()

    assert response.status_code == 200
    body = response.json()
    assert body["source_language"] == "en"
    assert body["target_language"] == "ar"
    assert body["translated_text"] == "مرحبا بالعالم"
    assert body["detected_language"] == {"language": "en", "confidence": 96.5}


def test_detect_language_success() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.method == "POST"
        assert request.url.path == "/detect"
        payload = json.loads(request.content.decode("utf-8"))
        assert payload["q"] == "Buenos días"
        return httpx.Response(
            200,
            json=[
                {"language": "pt", "confidence": 12.0},
                {"language": "es", "confidence": 91.5},
            ],
        )

    _override_service(handler)
    try:
        response = client.post(
            "/api/v1/translator/detect",
            json={"text": "Buenos días"},
        )
    finally:
        _clear_overrides()

    assert response.status_code == 200
    body = response.json()
    assert body["detected_language"] == "es"
    assert body["confidence"] == 91.5
    assert [c["language"] for c in body["candidates"]] == ["es", "pt"]


def test_detect_language_empty_result_returns_422() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json=[])

    _override_service(handler)
    try:
        response = client.post(
            "/api/v1/translator/detect",
            json={"text": "???"},
        )
    finally:
        _clear_overrides()

    assert response.status_code == 422
    assert response.json()["detail"]["code"] == "language_detection_failed"


def test_translate_rejects_empty_and_oversized_text() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        raise AssertionError("Provider must not be called for invalid text")

    _override_service(handler)
    try:
        empty_resp = client.post(
            "/api/v1/translator/translate",
            json={"text": "   ", "source_language": "fr", "target_language": "en"},
        )
        long_resp = client.post(
            "/api/v1/translator/translate",
            json={"text": "a" * 5001, "source_language": "fr", "target_language": "en"},
        )
        detect_empty = client.post(
            "/api/v1/translator/detect",
            json={"text": ""},
        )
    finally:
        _clear_overrides()

    assert empty_resp.status_code == 400
    assert empty_resp.json()["detail"]["code"] == "invalid_text"
    assert long_resp.status_code == 400
    assert long_resp.json()["detail"]["code"] == "invalid_text"
    assert detect_empty.status_code == 400
    assert detect_empty.json()["detail"]["code"] == "invalid_text"


def test_translate_rejects_invalid_language_and_same_language_pair() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        raise AssertionError("Provider must not be called for invalid languages")

    _override_service(handler)
    try:
        bad_source = client.post(
            "/api/v1/translator/translate",
            json={"text": "Hallo", "source_language": "de", "target_language": "en"},
        )
        bad_target = client.post(
            "/api/v1/translator/translate",
            json={"text": "Hello", "source_language": "en", "target_language": "it"},
        )
        same_pair = client.post(
            "/api/v1/translator/translate",
            json={"text": "Bonjour", "source_language": "fr", "target_language": "fr"},
        )
    finally:
        _clear_overrides()

    assert bad_source.status_code == 400
    assert bad_source.json()["detail"]["code"] == "unsupported_language"
    assert bad_target.status_code == 400
    assert bad_target.json()["detail"]["code"] == "unsupported_language"
    assert same_pair.status_code == 400
    assert same_pair.json()["detail"]["code"] == "unsupported_language_pair"


def test_translate_rejects_pair_not_supported_by_provider() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        if request.url.path == "/languages":
            return httpx.Response(
                200,
                json=[
                    {"code": "en", "name": "English", "targets": ["fr"]},
                    {"code": "fr", "name": "French", "targets": ["en"]},
                ],
            )
        raise AssertionError("/translate must not be called for unverified pair")

    _override_service(handler)
    try:
        response = client.post(
            "/api/v1/translator/translate",
            json={"text": "Hello", "source_language": "en", "target_language": "ar"},
        )
    finally:
        _clear_overrides()

    assert response.status_code == 400
    assert response.json()["detail"]["code"] == "unsupported_language_pair"


def test_translate_handles_provider_errors_and_timeouts() -> None:
    def timeout_handler(request: httpx.Request) -> httpx.Response:
        if request.url.path == "/languages":
            return httpx.Response(200, json=SAMPLE_LANGUAGES)
        raise httpx.ReadTimeout("Timed out", request=request)

    _override_service(timeout_handler)
    try:
        timeout_resp = client.post(
            "/api/v1/translator/translate",
            json={"text": "Bonjour", "source_language": "fr", "target_language": "en"},
        )
    finally:
        _clear_overrides()

    assert timeout_resp.status_code == 504
    assert timeout_resp.json()["detail"]["code"] == "provider_timeout"

    def connect_error_handler(request: httpx.Request) -> httpx.Response:
        raise httpx.ConnectError("Connection refused", request=request)

    _override_service(connect_error_handler)
    try:
        unavailable_resp = client.get("/api/v1/translator/languages")
    finally:
        _clear_overrides()

    assert unavailable_resp.status_code == 503
    assert unavailable_resp.json()["detail"]["code"] == "provider_unavailable"

    def auth_error_handler(request: httpx.Request) -> httpx.Response:
        if request.url.path == "/languages":
            return httpx.Response(200, json=SAMPLE_LANGUAGES)
        return httpx.Response(403, json={"error": "Invalid API key secret-value"})

    _override_service(auth_error_handler, api_key="secret-value")
    try:
        auth_resp = client.post(
            "/api/v1/translator/translate",
            json={"text": "Bonjour", "source_language": "fr", "target_language": "en"},
        )
    finally:
        _clear_overrides()

    assert auth_resp.status_code == 502
    assert auth_resp.json()["detail"]["code"] == "provider_auth_error"
    assert "secret-value" not in json.dumps(auth_resp.json())

    def invalid_payload_handler(request: httpx.Request) -> httpx.Response:
        if request.url.path == "/languages":
            return httpx.Response(200, json=SAMPLE_LANGUAGES)
        return httpx.Response(200, json={"unexpected": "field"})

    _override_service(invalid_payload_handler)
    try:
        invalid_resp = client.post(
            "/api/v1/translator/translate",
            json={"text": "Bonjour", "source_language": "fr", "target_language": "en"},
        )
    finally:
        _clear_overrides()

    assert invalid_resp.status_code == 502
    assert invalid_resp.json()["detail"]["code"] == "provider_error"
