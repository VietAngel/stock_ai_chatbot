"""
Chat API hoàn chỉnh với WebSocket streaming.
"""

from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app.graph.chat_graph import run_chat_graph
from app.schemas.chat import ChatMessage, ChatResponse

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(message: ChatMessage):
    """Chat thông thường - response hoàn chỉnh."""
    result = await run_chat_graph(
        user_message=message.message, ticker=message.ticker, portfolio=message.portfolio
    )

    return ChatResponse(
        response=result["response"],
        sources=result.get("sources", []),
        disclaimer="⚠️ Đây KHÔNG phải lời khuyên đầu tư. Tham khảo chuyên gia tài chính.",
    )


@router.websocket("/stream")
async def websocket_stream(websocket: WebSocket):
    """
    WebSocket streaming - stream từng chunk response.
    Client connect → gửi message → nhận stream tokens.
    """
    await websocket.accept()

    try:
        # Nhận message từ client
        data = await websocket.receive_text()
        message_obj = ChatMessage.model_validate_json(data)

        await websocket.send_text('{"type": "start", "message": "Đang phân tích..."}')

        # Chạy LangGraph (mock streaming - split response thành chunks)
        result = await run_chat_graph(
            user_message=message_obj.message,
            ticker=message_obj.ticker,
            portfolio=message_obj.portfolio,
        )

        # Stream từng chunk (mô phỏng token streaming)
        chunks = result["response"].split(" ")  # Split by words
        for i, chunk in enumerate(chunks):
            await websocket.send_json(
                {"type": "token", "delta": chunk + " ", "index": i}
            )

        # Final chunk
        await websocket.send_json(
            {
                "type": "end",
                "sources": result.get("sources", []),
                "disclaimer": "⚠️ Đây KHÔNG phải lời khuyên đầu tư.",
            }
        )

    except WebSocketDisconnect:
        print("Client disconnected")
    except Exception as e:
        await websocket.send_text(f'{"error": str(e)}')
