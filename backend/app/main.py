
from fastapi import FastAPI
from app.core.config import settings
from sqlalchemy import text
from app.db.database import engine
from app.api.auth import router as auth_router

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Industrial Knowledge Management Platform"
)

app.include_router(auth_router)

@app.get("/")
def home():
    return {
        "message": "Welcome to KnowForge AI",
        "status": "Running",
        "version": settings.APP_VERSION
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": settings.APP_NAME
    }

@app.get("/test-db")
def test_database():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "success",
            "message": "PostgreSQL connected successfully!",
            "database": "knowforge_db"
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }