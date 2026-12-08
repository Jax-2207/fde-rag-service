from fastapi import FastAPI
from app.core.config import Settings

app=FastAPI(title=Settings().APP_NAME)

@app.get("/healthz")
def health_check():
    return {
        "status":"ok",
        "app": settings.APP_NAME
    }