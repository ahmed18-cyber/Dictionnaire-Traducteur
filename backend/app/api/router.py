"""Central API router aggregating feature module routers."""

from fastapi import APIRouter

from app.modules.dictionary.router import router as dictionary_router
from app.modules.translator.router import router as translator_router

api_router = APIRouter()
api_router.include_router(dictionary_router, prefix="/dictionary", tags=["dictionary"])
api_router.include_router(translator_router, prefix="/translator", tags=["translator"])
