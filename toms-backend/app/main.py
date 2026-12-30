import os

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()

from .database import Base, engine
from .routers import (
    incidents,
    stats,
    reference,
    breakdowns,
    auth,
    users
)

APP_ENV = os.getenv("APP_ENV", "local")

ALLOWED_ORIGINS = [
    origin.strip()
    for origin in os.getenv(
        "ALLOWED_ORIGINS",
        "http://localhost,http://localhost:5173,http://127.0.0.1:5173"
    ).split(",")
    if origin.strip()
]

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="TOMS API",
    version="1.0.0",
    docs_url=None if APP_ENV == "production" else "/docs",
    redoc_url=None if APP_ENV == "production" else "/redoc",
    openapi_url=None if APP_ENV == "production" else "/openapi.json"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(incidents.router)
app.include_router(stats.router)
app.include_router(reference.router)
app.include_router(breakdowns.router)


@app.get("/api/health")
def health():
    return {"status": "ok"}