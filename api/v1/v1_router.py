"""
This module sets up the API router for version 1 of the LLMORC service.

It includes the LLMORC router and prefixes all routes with `/api/v1/llmorc`.
"""
from fastapi import APIRouter
from api.v1.routes import llm_orc_router, cloudinary_orc_router

router = APIRouter(prefix="/api/v1/exgate")

router.include_router(llm_orc_router)
router.include_router(cloudinary_orc_router)