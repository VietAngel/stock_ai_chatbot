"""
News RAG Service - Mock financial news retrieval.
"""


async def get_news_context(ticker: str | None = None) -> str:
    """
    Trả về context tin tức cho LLM.
    Mock - real version sẽ dùng embeddings + vector store.
    """
    if not ticker:
        return "Không có tin tức cụ thể."

    mock_news = f"""
📰 TIN TỨC {ticker.upper()} (Mock):
• Doanh thu Q4/2025 tăng 15% YoY
• Khối ngoại mua ròng 500 tỷ
• Dự báo tăng trưởng 2026: 12-15%
• Nguồn: Cafef, Vietstock (2026-02-25)
    """.strip()

    return mock_news
