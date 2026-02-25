"""
Entry point chính của FastAPI app.
Chứa: app instance, middleware, startup/shutdown events, routers.
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1 import chat, health
from app.core.config import settings
from app.core.redis_client import lifespan as redis_lifespan


# Lifecycle events
@asynccontextmanager
async def lifespan(app_: FastAPI):
    """Combined lifespan."""
    async with redis_lifespan():
        yield


# App instance
app = FastAPI(
    title="Stock Market AI Chatbot",
    description="Production-ready stock analysis chatbot",
    version="1.0.0",
    lifespan=lifespan,  # ✅ Fixed
)

# CORS middleware (cho frontend web/mobile)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Production: chỉ định domain cụ thể
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API routers
app.include_router(health.router, prefix="/api/v1", tags=["health"])
app.include_router(chat.router, prefix="/api/v1", tags=["chat"])


# Root endpoint
@app.get("/")
async def root():
    """Health check đơn giản cho root."""
    return {
        "message": "Stock AI Chatbot API is running!",
        "version": "1.0.0",
        "docs": "/api/v1/docs",  # Swagger UI
    }
