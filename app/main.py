import logging
from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI

from app.config import settings

logging.basicConfig(
    level=getattr(logging, settings.log_level.upper(), logging.INFO),
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)
logger = logging.getLogger("polcity")


@asynccontextmanager
async def lifespan(_: FastAPI):
    logger.info("PolCity foundation service starting")
    yield
    logger.info("PolCity foundation service stopping")


app = FastAPI(
    title="PolCity",
    description="Foundation API and health endpoint for the PolCity Telegram game.",
    version="0.1.0",
    lifespan=lifespan,
)


@app.get("/health", tags=["operations"])
async def health() -> dict[str, str]:
    return {"status": "ok", "service": "polcity"}


def run() -> None:
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=settings.port,
        log_level=settings.log_level.lower(),
    )
