"""
Health check endpoints.
Kiểm tra trạng thái hệ thống.
"""

from fastapi import APIRouter

from app.core.redis_client import get_redis_client  # ✅ Fixed import

router = APIRouter()


@router.get("/health")
async def health_check():
    """
    Health check toàn diện.
    Trả về OK khi tất cả services ready.
    """
    status = {"status": "healthy", "services": {}}

    # Check Redis
    try:
        client = await get_redis_client()
        await client.ping()
        status["services"]["redis"] = "healthy"
    except Exception as e:
        status["status"] = "degraded"
        status["services"]["redis"] = f"unhealthy: {str(e)}"

    return status
