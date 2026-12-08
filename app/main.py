from fastapi import FastAPI
from app.core.config import settings

app=FastAPI(title=settings.APP_NAME)

@app.get("/healthz")
def health_check() -> dict[str, str]:
    return {
        "status":"ok",
        "app": settings.APP_NAME
    }