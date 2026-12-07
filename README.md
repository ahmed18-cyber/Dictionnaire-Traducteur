# Dictionnaire & Traducteur

Application web multilingue réunissant un dictionnaire lexicographique et un traducteur de textes dans une interface française épurée (design *Porcelain* avec astrolabe linguistique 3D interactif).

Langues prises en charge : **Français (`fr`)**, **English (`en`)**, **العربية (`ar`, avec support RTL complet)** et **Español (`es`)**.

---

## 1. Fonctionnalités implémentées

### Dictionnaire (`FreeDictionaryAPI.com`)
- Recherche de mots dans les quatre langues vérifiées (`fr`, `en`, `ar`, `es`).
- Affichage structuré par catégorie grammaticale : définitions (3 initialement avec extension `"Afficher toutes les définitions"`), prononciations phonétiques (API/IPA), formes fléchies, exemples (2 initialement avec extension), citations repliables, synonymes, antonymes et traductions associées groupées sur les 4 langues cibles.
- Attribution Wiktionary et licence **CC BY-SA 4.0** avec lien vers l’article source.
- Historique des recherches récentes et liste de favoris persistés dans `localStorage`.

### Traducteur (`LibreTranslate` / Argos Translate)
- Vérification dynamique des langues et paires disponibles auprès du serveur (`/api/v1/translator/languages`).
- Traduction de texte (jusqu'à 5 000 caractères) avec détection automatique de la langue source (`auto`) et indicateur de confiance.
- Inversion rapide des langues lorsque la paire réciproque est disponible, copie en un clic et réinitialisation.
- Support natif de l’alignement droite-à-gauche (RTL) pour l’arabe.
- Historique et favoris de traductions persistés localement dans `localStorage`.

### Interface & Expérience 3D
- Navigation par barre latérale responsive (tiroir mobile accessible).
- Page d’accueil éditoriale intégrant un **astrolabe linguistique 3D interactif** (`Three.js` / `@react-three/fiber`) réactif au survol des langues, au mouvement du pointeur et respectant `prefers-reduced-motion`, avec chargement différé (`React.lazy`) et repli statique si WebGL est indisponible.

---

## 2. Architecture du projet

```text
Dictionnaire-Traducteur/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   ├── routes/health.py
│   │   │   └── router.py
│   │   ├── core/config.py
│   │   ├── modules/
│   │   │   ├── dictionary/        # client, exceptions, router, schemas, service
│   │   │   └── translator/        # client, exceptions, router, schemas, service
│   │   └── main.py
│   ├── pyproject.toml
│   ├── requirements.txt
│   └── requirements-dev.txt
├── docs/
│   └── architecture.md
├── frontend/
│   ├── public/favicon.svg
│   ├── src/
│   │   ├── components/
│   │   │   ├── 3d/                # CanvasContainer, Scene, LinguaSculpture, Environment
│   │   │   ├── common/            # EmptyState, ErrorBanner, LanguageSelect, LoadingState
│   │   │   ├── dictionary/        # DictionarySearchForm, DictionaryResults, DictionarySavedPanel
│   │   │   ├── layout/            # AppLayout, Sidebar
│   │   │   └── translator/        # TranslatorForm, TranslatorSavedPanel
│   │   ├── config/env.ts
│   │   ├── pages/                 # LandingPage, DictionaryPage, TranslatorPage
│   │   ├── services/              # apiClient, dictionaryApi, translatorApi
│   │   ├── types/                 # api, dictionary, navigation, translator, user
│   │   └── utils/                 # language, storage
│   ├── index.html
│   ├── package.json
│   └── vite.config.ts
├── tests/
│   └── backend/
│       ├── test_dictionary.py
│       ├── test_health.py
│       └── test_translator.py
├── .env.example
├── .gitignore
└── README.md
```

---

## 3. Prérequis

- **Node.js** 18+ et **npm**
- **Python** 3.11+
- **LibreTranslate** (instance locale sur `http://127.0.0.1:5000` ou serveur distant configuré via `TRANSLATOR_API_BASE_URL` / `TRANSLATOR_API_KEY`) pour la traduction en direct.

---

## 4. Lancement de l’application

### 4.1 Service LibreTranslate (pour la traduction en direct)

```powershell
libretranslate --host 127.0.0.1 --port 5000 --load-only en,fr,ar,es
```

### 4.2 Backend FastAPI

Depuis `backend/` :

```powershell
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Points d’accès :
- Santé : `http://127.0.0.1:8000/health`
- Documentation OpenAPI : `http://127.0.0.1:8000/docs`
- Dictionnaire : `/api/v1/dictionary/languages`, `/api/v1/dictionary/{language}/{word}`
- Traducteur : `/api/v1/translator/languages`, `/api/v1/translator/translate`, `/api/v1/translator/detect`

### 4.3 Frontend React + Vite

Dans un autre terminal, depuis `frontend/` :

```powershell
cd frontend
npm install
npm run dev
```

Application accessible sur `http://localhost:5173`.

---

## 5. Tests et vérifications

### Backend (depuis `backend/`)

```powershell
pip install -r requirements-dev.txt
python -m pytest -v
```

### Frontend (depuis `frontend/`)

```powershell
npm run lint
npx tsc -b
npm run build
```
