# Backend Domain Modules

This directory is reserved for independent domain modules.

Planned modules:
- `dictionary/` — dictionary lookup and word metadata logic
- `translator/` — text translation logic

Recommended layout per module:
```text
<module_name>/
├── __init__.py
├── router.py    # FastAPI endpoints mounted in app/api/router.py
├── schemas.py   # Pydantic request/response models
└── service.py   # Business logic decoupled from HTTP transport
```
