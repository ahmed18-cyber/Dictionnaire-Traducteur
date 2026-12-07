# Architecture Overview

## Overview

**Dictionnaire & Traducteur** follows a modular client-server architecture with clear separation between the React + TypeScript + Vite frontend and the Python + FastAPI backend.

## Backend (`backend/`)

- **Application factory (`app/main.py`)**: Configures FastAPI, CORS (`CORS_ORIGINS`), the unversioned `/health` probe, and the `/api/v1` router.
- **Configuration (`app/core/config.py`)**: Loads settings from environment variables (`APP_NAME`, `APP_ENV`, `CORS_ORIGINS`, `DICTIONARY_API_BASE_URL`, `DICTIONARY_API_TIMEOUT_SECONDS`, `TRANSLATOR_API_BASE_URL`, `TRANSLATOR_API_KEY`, `TRANSLATOR_API_TIMEOUT_SECONDS`).
- **Dictionary module (`app/modules/dictionary/`)**:
  - `client.py`: Async `httpx` client for FreeDictionaryAPI v1 with explicit timeouts and error mapping.
  - `service.py`: Validates `fr`, `en`, `ar`, `es` and word inputs, verifies supported languages against the provider, normalizes entries/senses/forms/pronunciations/translations, and preserves Wiktionary CC BY-SA 4.0 attribution.
  - `router.py`: Exposes `GET /api/v1/dictionary/languages` and `GET /api/v1/dictionary/{language}/{word}`.
- **Translator module (`app/modules/translator/`)**:
  - `client.py`: Async `httpx` client for LibreTranslate (`/languages`, `/translate`, `/detect`) keeping API keys strictly server-side.
  - `service.py`: Validates input text (1–5000 chars), verifies active language pairs against the provider, supports `source_language="auto"`, and normalizes outputs.
  - `router.py`: Exposes `GET /api/v1/translator/languages`, `POST /api/v1/translator/translate`, and `POST /api/v1/translator/detect`.

## Frontend (`frontend/`)

- **Design System (`src/index.css`, `src/App.css`)**: Editorial *Porcelain* palette (`#F5F4F0` canvas, `#FFFFFF` cards, `#5B6152` accent, serif display headings + sans-serif body) with responsive desktop sidebar / mobile drawer and Arabic RTL support (`dir="rtl"`, `lang="ar"`).
- **3D Layer (`src/components/3d/`)**: Lazy-loaded interactive Three.js / React Three Fiber architectural astrolabe (`LinguaSculpture`) responding to hovered/selected languages and pointer motion, with reduced-motion and WebGL fallbacks.
- **API Layer (`src/services/`)**: Centralized `apiFetch` wrapper targeting `${VITE_API_BASE_URL}/api/v1/...` with French error messages.
- **Local Persistence (`src/utils/storage.ts`)**: Stores dictionary and translator history and favorites in `localStorage` without requiring a backend database.
