"""
LangGraph workflow chính - điều phối toàn bộ chatbot.
Nodes: intent → tools → risk guard → LLM.
"""

import json
from typing import Annotated, Sequence, TypedDict

from langgraph.graph import END, StateGraph
from langgraph.graph.message import add_messages
from pydantic import BaseModel

from app.llm.gemini_client import get_llm_client  # Sẽ tạo sau
from app.services.news_service import get_news_context  # Sẽ tạo sau
from app.services.stock_service import get_stock_data  # Sẽ tạo sau


# State schema - dữ liệu truyền giữa các nodes
class ChatState(TypedDict):
    messages: Annotated[Sequence[str], add_messages]
    ticker: str | None
    stock_data: dict | None
    news_context: str | None
    intent: str | None
    final_response: str | None


# SYSTEM PROMPT - định nghĩa role của bot
SYSTEM_PROMPT = """
Bạn là trợ lý phân tích chứng khoán. Nhiệm vụ:
1. Phân tích dữ liệu thị trường KHÁCH QUAN
2. KHÔNG đưa lời khuyên đầu tư cụ thể
3. Luôn thêm disclaimer về rủi ro

Dữ liệu có sẵn:
- stock_data: {stock_data}
- news_context: {news_context}

Intent: {intent}
User: {messages}
"""

# ═══════════════════════════════════════════════════════════════════════════════


async def classify_intent(state: ChatState) -> ChatState:
    """Node 1: Phân loại intent từ user message."""
    user_msg = state["messages"][-1]  # Latest message

    # Simple keyword-based intent classification (có thể dùng LLM sau)
    msg_lower = user_msg.content.lower()

    if any(word in msg_lower for word in ["vnindex", "chỉ số", "thị trường"]):
        intent = "market_overview"
    elif any(word in msg_lower for word in ["danh mục", "portfolio"]):
        intent = "portfolio_analysis"
    elif state.get("ticker"):
        intent = "stock_analysis"
    else:
        intent = "general_chat"

    return {"intent": intent}


async def call_tools(state: ChatState) -> ChatState:
    """Node 2: Gọi tools theo intent."""
    ticker = state.get("ticker")

    # Mock stock data (thay bằng real API sau)
    if ticker:
        state["stock_data"] = {"price": 45000, "change": "+2.5%", "volume": "1.2M"}

    # Mock news
    if ticker:
        state["news_context"] = f"Tin tức mới nhất về {ticker}: Tăng trưởng ổn định."

    return state


async def risk_guard(state: ChatState) -> ChatState:
    """Node 3: Kiểm tra rủi ro - đảm bảo không đưa lời khuyên đầu tư."""
    response = state.get("final_response", "")

    # Thêm disclaimer nếu chưa có
    if "KHÔNG phải lời khuyên" not in response:
        response += "\n\n⚠️ LƯU Ý: Đây KHÔNG phải lời khuyên đầu tư."

    return {"final_response": response}


async def llm_node(state: ChatState) -> ChatState:
    """Real LLM call với context đầy đủ."""
    client = get_llm_client()

    # Rich context cho LLM
    context = f"""
📈 STOCK DATA: {json.dumps(state.get('stock_data', {}), indent=2)}
📰 NEWS: {state.get('news_context', 'No news')}
    """.strip()

    prompt = f"""
{context}

INTENT: {state['intent']}
USER: {state['messages'][-1].content}

Phân tích KHÁCH QUAN, KHÔNG đưa lời khuyên đầu tư cụ thể.
Trả lời tự nhiên bằng tiếng Việt.
"""

    # Real Gemini call
    response = await client.generate(prompt)
    return {"final_response": response}


# Router function - quyết định node tiếp theo
def should_continue(state: ChatState):
    """Router: quyết định flow tiếp theo."""
    if state.get("final_response"):
        return END
    return "tools"


# ═══════════════════════════════════════════════════════════════════════════════

# BUILD GRAPH
workflow = StateGraph(ChatState)

# Add nodes
workflow.add_node("intent", classify_intent)
workflow.add_node("tools", call_tools)
workflow.add_node("llm", llm_node)
workflow.add_node("risk_guard", risk_guard)

# Add edges
workflow.set_entry_point("intent")
workflow.add_conditional_edges("intent", should_continue, {"tools": "tools", END: END})
workflow.add_edge("tools", "llm")
workflow.add_edge("llm", "risk_guard")
workflow.add_edge("risk_guard", END)

# Compile graph
chat_graph = workflow.compile()


# PUBLIC API
async def run_chat_graph(
    user_message: str, ticker: str | None = None, portfolio: list | None = None
) -> dict:
    """
    Entry point public - chạy toàn bộ workflow.
    """
    initial_state = {
        "messages": [user_message],
        "ticker": ticker,
        "portfolio": portfolio,
    }

    result = await chat_graph.ainvoke(initial_state)
    return {
        "response": result["final_response"],
        "sources": ["stock_api", "news"] if result.get("stock_data") else [],
        "intent": result["intent"],
    }
