"""
This is the main application file for the Cognexus LLMORC service.

It initializes the FastAPI application and includes the API router for version 1.
"""
from fastapi import FastAPI
from api.v1.v1_router import router
from config import init_cloudinary

app = FastAPI()
init_cloudinary()

app.include_router(router)