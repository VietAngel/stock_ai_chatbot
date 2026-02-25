"""
Redis client - FIXED version với global instance.
"""

import json
from contextlib import asynccontextmanager

import redis.asyncio as redis

from app.core.config import settings

# Global Redis client instance
_client: redis.Redis | None = None


async def init_redis():
    """Khởi tạo Redis client global."""
    global _client
    if _client is None:
        _client = redis.Redis(
            host=settings.redis_host,
            port=settings.redis_port,
            db=settings.redis_db,
            decode_responses=True,
            max_connections=10,
        )
        # Test connection
        await _client.ping()
    return _client


async def get_redis_client() -> redis.Redis:
    """Lấy Redis client đã init."""
    if _client is None:
        await init_redis()
    return _client


# Cache helpers
async def get_cache(key: str) -> str | None:
    client = await get_redis_client()
    return await client.get(key)


async def set_cache(key: str, value: str, ttl: int):
    client = await get_redis_client()
    await client.setex(key, ttl, value)


async def delete_cache(key: str):
    client = await get_redis_client()
    await client.delete(key)


# Lifespan cho FastAPI (simplified)
@asynccontextmanager
async def lifespan():
    """Redis lifespan cho FastAPI."""
    await init_redis()
    print("✅ Redis connected successfully")
    yield
    global _client
    if _client:
        await _client.close()
        print("👋 Redis closed")
