"""
Pydantic schemas cho chat API.
Dùng để validate input/output, type hints.
"""

from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field


class ChatMessage(BaseModel):
    """Message từ user."""

    message: str = Field(..., min_length=1, max_length=2000)
    ticker: Optional[str] = Field(None, pattern=r"^[A-Z]{3,5}$")  # VCB, VNM, etc.
    portfolio: Optional[List[dict]] = Field(
        None, description="[{ticker: str, quantity: float}]"
    )


class ChatResponse(BaseModel):
    """Response từ system."""

    response: str
    sources: List[str] = Field(
        default_factory=list, description="Nguồn data: Stock API, News, etc."
    )
    timestamp: datetime = Field(default_factory=datetime.now)
    disclaimer: str = Field(..., description="Cảnh báo rủi ro đầu tư")


class ChatStreamChunk(BaseModel):
    """Chunk cho streaming response."""

    delta: str  # Token mới
    done: bool
