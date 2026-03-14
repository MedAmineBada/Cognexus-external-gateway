"""
This is the main application file for the Cognexus LLMORC service.

It initializes the FastAPI application and includes the API router for version 1.
"""
from http.client import HTTPException

import uvicorn
from fastapi import FastAPI

from api.v1.utils import exception_handler, http_exception_handler
from api.v1.v1_router import router
from config import init_cloudinary

app = FastAPI()
init_cloudinary()

app.include_router(router)
app.exception_handler(HTTPException)(http_exception_handler)
app.exception_handler(Exception)(exception_handler)

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8013,
    )
