from fastapi import APIRouter
from api.v1.routes import llmorc_router

router = APIRouter(prefix="/api/v1/llmorc")

router.include_router(llmorc_router)