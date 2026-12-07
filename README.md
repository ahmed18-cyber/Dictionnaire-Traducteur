# Dictionnaire & Traducteur

A multilingual web application combining a lexical dictionary and a text translator in a clean, French-language interface. Built with **React, TypeScript, Python, and FastAPI**, it features an interactive 3D linguistic astrolabe.

## Overview

Dictionnaire & Traducteur brings two language tools together in one application:

- **Dictionary:** Explore word meanings, pronunciations, grammatical categories, examples, synonyms, antonyms, and related translations.
- **Translator:** Translate text between supported languages using LibreTranslate, with automatic source-language detection.
- **Personal workspace:** Keep track of recent searches, translation history, and favorites using browser local storage.
- **Interactive experience:** Explore languages through a 3D linguistic astrolabe.

The interface is designed in French and follows the **Porcelain** visual identity.

## Features

### 1. Multilingual Dictionary

Powered by [FreeDictionaryAPI](https://freedictionaryapi.com/).

- Search for words in four supported languages.
- Display definitions organized by grammatical category.
- Show phonetic transcriptions and pronunciations when available.
- Explore inflected forms, usage examples, synonyms, and antonyms.
- Access related translations across supported languages.
- Expand definitions and examples to explore additional information.
- Display source attribution and Wiktionary licensing information.
- Save favorite words and access recent searches.

### 2. Text Translator

Powered by [LibreTranslate](https://libretranslate.com/) and Argos Translate.

- Dynamically retrieve available languages and translation pairs.
- Translate text between supported language pairs.
- Automatically detect the source language when supported by the translation provider.
- Swap source and target languages when the reverse pair is available.
- Copy translated text and reset the translation workspace.
- Maintain translation history and favorites.
- Support right-to-left text presentation for Arabic.

### 3. Interactive 3D Linguistic Astrolabe

- Three-dimensional language visualization built with Three.js and React Three Fiber.
- Interactive language elements.
- Lazy-loaded 3D components.
- Reduced-motion support through `prefers-reduced-motion`.
- Static fallback when WebGL is unavailable.

### 4. User Experience

- Responsive layout for desktop and mobile screens.
- French-language interface.
- Mobile navigation drawer.
- Persistent favorites and history through `localStorage`.
- Arabic right-to-left text support.

## Supported Languages

| Language | Code | Dictionary | Translation |
|---|---|---|---|
| French | `fr` | Yes | Depends on provider |
| English | `en` | Yes | Depends on provider |
| Arabic | `ar` | Yes | Depends on provider |
| Spanish | `es` | Yes | Depends on provider |

Translation availability depends on the language pairs enabled by the LibreTranslate server.

## Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | React 19, TypeScript, Vite |
| 3D visualization | Three.js, React Three Fiber, Drei |
| Backend | Python 3.11+, FastAPI |
| HTTP communication | HTTPX |
| Dictionary provider | FreeDictionaryAPI |
| Translation engine | LibreTranslate / Argos Translate |
| Local persistence | Browser localStorage |
| Testing | Pytest, FastAPI TestClient |
| Code quality | Oxlint, TypeScript |

## Architecture

The application follows a frontend/backend architecture. The React frontend communicates with the FastAPI backend through REST API endpoints. The backend handles requests to the external dictionary and translation providers.

```text
Dictionnaire-Traducteur/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── modules/
│   │   │   ├── dictionary/
│   │   │   └── translator/
│   │   └── main.py
│   ├── pyproject.toml
│   ├── requirements.txt
│   └── requirements-dev.txt
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── 3d/
│   │   │   ├── common/
│   │   │   ├── dictionary/
│   │   │   ├── layout/
│   │   │   └── translator/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── types/
│   │   └── utils/
│   └── package.json
│
├── tests/
│   └── backend/
│
├── docs/
│   └── architecture.md
│
├── .env.example
├── .gitignore
└── README.md
```

## Getting Started

### Prerequisites

Install the following tools before running the project:

- [Python 3.11 or later](https://www.python.org/downloads/)
- [Node.js](https://nodejs.org/) and npm
- [Git](https://git-scm.com/)
- A running LibreTranslate instance with the required language models.

### 1. Clone the repository

```powershell
git clone https://github.com/ahmed18-cyber/Dictionnaire-Traducteur.git
cd Dictionnaire-Traducteur
```

### 2. Start LibreTranslate

The translator backend requires a running LibreTranslate server.

For a local installation, start it with:

```powershell
libretranslate --host 127.0.0.1 --port 5000 --load-only en,fr,ar,es
```

Make sure the required language models are installed and available.

The default backend translation URL is:

```text
http://127.0.0.1:5000
```

### 3. Start the FastAPI backend

Open a PowerShell terminal from the project root:

```powershell
cd backend
```

Install the Python dependencies:

```powershell
pip install -r requirements.txt
```

Start the API server:

```powershell
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

The backend will be available at:

- API: `http://127.0.0.1:8000`
- Interactive API documentation: `http://127.0.0.1:8000/docs`
- Health check: `http://127.0.0.1:8000/health`

### 4. Start the React frontend

Open another PowerShell terminal from the project root:

```powershell
cd frontend
```

Install the JavaScript dependencies:

```powershell
npm install
```

Start the development server:

```powershell
npm run dev
```

Open the URL displayed by Vite, normally:

```text
http://localhost:5173
```

**Important:** Keep LibreTranslate, FastAPI, and the Vite development server running while using the application.

## API Endpoints

The backend exposes its application routes under the `/api/v1` prefix.

### Dictionary

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/v1/dictionary/languages` | Retrieve supported dictionary languages |
| GET | `/api/v1/dictionary/{language}/{word}` | Look up a word |

### Translator

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/v1/translator/languages` | Retrieve available translation languages and pairs |
| POST | `/api/v1/translator/translate` | Translate text |
| POST | `/api/v1/translator/detect` | Detect the language of text |

### System

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check backend health |
| GET | `/docs` | Open interactive API documentation |

For request parameters, schemas, and response examples, use the FastAPI documentation at `/docs`.

## Testing

The backend includes automated tests for dictionary functionality, translation functionality, configuration handling, and the health endpoint.

### Backend tests

From the `backend/` directory:

Install development dependencies:

```powershell
pip install -r requirements-dev.txt
```

Run the test suite:

```powershell
python -m pytest -v
```

**Current verified result: 25 tests passed.**

### Frontend checks

From the `frontend/` directory:

Run the linter:

```powershell
npm run lint
```

Build the production frontend:

```powershell
npm run build
```

The build command runs TypeScript project checks before generating the Vite production build.

## Configuration

The backend uses environment variables for application settings and external service configuration.

Important defaults include:

| Setting | Default |
|---|---|
| Application environment | `development` |
| API prefix | `/api/v1` |
| Backend port | `8000` |
| Frontend development port | `5173` |
| LibreTranslate URL | `http://127.0.0.1:5000` |
| Dictionary provider | `https://freedictionaryapi.com/api/v1` |

The current configuration reads environment variables through Python's `os.getenv()`. A `.env` file is not automatically loaded by the current configuration implementation.

Do not commit private API keys or credentials to the repository.

## Data and Privacy

- Search history and favorites are stored in the browser's `localStorage`.
- Dictionary and translation requests are processed through the backend and their respective external providers.
- Translation availability depends on the configured LibreTranslate instance and installed language models.

## Attribution

Dictionary information is provided through FreeDictionaryAPI and includes Wiktionary attribution where applicable. Wiktionary content is distributed under the **Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)** license.

- [FreeDictionaryAPI](https://freedictionaryapi.com/)
- [Wiktionary](https://www.wiktionary.org/)
- [Creative Commons BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

## Author

**Ahmed CHAIR**

GitHub: [@ahmed18-cyber](https://github.com/ahmed18-cyber)

Academic context: Techniques du Web et Architectures Distribuées
École Supérieure de Technologie de Tétouan
Université Abdelmalek Essaâdi
---

*Dictionnaire & Traducteur — Bringing languages together through technology.*
