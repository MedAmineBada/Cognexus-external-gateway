from fastapi import FastAPI
from api.v1.v1_router import router

app = FastAPI()
app.include_router(router)