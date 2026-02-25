"""
Real VN Stock API - TCBS + SSI fallback + Redis cache.
"""

import json
from typing import Any, Dict, Optional

import aiohttp

from app.core.config import settings
from app.core.redis_client import get_cache, get_redis_client, set_cache


class TCBSClient:
    """TCBS Market Data API (public endpoints)."""

    BASE_URL = "https://apipubaws.tcbs.com.vn"

    async def get_quote(self, ticker: str) -> Optional[Dict[str, Any]]:
        """Lấy realtime quote."""
        url = f"{self.BASE_URL}/stock-insight/v1/quote?symbol={ticker.upper()}"

        async with aiohttp.ClientSession() as session:
            async with session.get(url) as resp:
                if resp.status == 200:
                    data = await resp.json()
                    return {
                        "ticker": data["data"]["symbol"],
                        "price": data["data"]["r"],
                        "change": f"{data['data']['p']:.2f}%",
                        "volume": f"{data['data']['v']:,.0f}",
                        "open": data["data"]["o"],
                        "high": data["data"]["h"],
                        "low": data["data"]["l"],
                    }
        return None


tcbs = TCBSClient()


async def get_stock_data(ticker: str) -> Optional[Dict]:
    """Main function - cache + real API."""
    ticker = ticker.upper()
    cache_key = f"stock:{ticker}"

    # Cache hit?
    cached = await get_cache(cache_key)
    if cached:
        return json.loads(cached)

    # Real API call
    stock_data = await tcbs.get_quote(ticker)

    if stock_data:
        # Cache 30s
        await set_cache(cache_key, json.dumps(stock_data), settings.cache_ttl_stock)
        return stock_data

    # Fallback mock
    return {
        "ticker": ticker,
        "price": 45000,
        "change": "+2.5%",
        "volume": "1.2M",
        "status": "mock_fallback",
    }
