from fastapi import FastAPI
from sqlalchemy import text

from app.core.config import settings
from app.core.database import engine

app = FastAPI(
    title="salefollow-ai",
    description="企业销售拜访纪要与跟进 Agent 系统",
    version="0.0.1",
)


@app.get("/")
def root():
    return {
        "message": "SalesFollow AI API is running",
        "version": "0.1.0",
    }


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "app_env": settings.APP_ENV,
    }


@app.get("/health/db")
def database_health_check():
    with engine.connect() as conn:
        conn.execute(text("SELECT 1"))

    return {
        "status": "ok",
        "database": "connected",
    }