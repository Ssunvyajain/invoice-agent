from fastapi import FastAPI
from a2a import router

app = FastAPI()

app.include_router(router)