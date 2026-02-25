"""
Cấu hình ứng dụng dùng Pydantic Settings.
Load từ .env file hoặc environment variables.
"""

from typing import Optional

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    Cấu hình chính của app.
    """

    # API Keys
    gemini_api_key: str

    # Redis
    redis_host: str = "localhost"
    redis_port: int = 6379
    redis_db: int = 0

    # FastAPI
    host: str = "0.0.0.0"
    port: int = 8000

    # JWT (tương lai)
    jwt_secret: Optional[str] = None
    jwt_algorithm: str = "HS256"
    jwt_expires_minutes: int = 60

    # Cache TTL (giây)
    cache_ttl_stock: int = 30
    cache_ttl_index: int = 60
    cache_ttl_news: int = 600  # 10 phút

    class Config:
        env_file = ".env"  # Load từ .env


# Global settings instance
settings = Settings()
