# Stock Market AI Chatbot – Architecture

## 1. Tổng quan kiến trúc

Kiến trúc logic:

Client (Web/Mobile)
        ↓
     Nginx (reverse proxy, SSL termination)
        ↓
    FastAPI (REST + WebSocket)
        ↓
    LangGraph (orchestration, routing, guardrails)
        ↓
 ┌───────────────┬──────────────┬─────────────┐
 │ Gemini LLM    │ Stock API    │ RAG Engine  │
 └───────────────┴──────────────┴─────────────┘
        ↓
      Redis (cache + memory + rate limiting)

---

## 2. Mô tả từng thành phần

### 2.1 FastAPI (`app/main.py`, `app/api/`)

- Chịu trách nhiệm:
  - Định nghĩa routes (`/chat`, `/stream`, `/health`).
  - Xử lý request/response.
  - Tích hợp middleware (auth, logging, CORS).
- Không chứa logic nghiệp vụ phức tạp, chỉ gọi vào services / graph.

### 2.2 LangGraph (`app/graph/`)

- Chịu trách nhiệm:
  - Định nghĩa graph gồm các node: intent_classifier, router, tools, risk_guard, llm_node.
  - Flow:
    1. Nhận input từ user.
    2. Phân loại intent.
    3. Quyết định node tiếp theo (Stock API, RAG, direct LLM).
    4. Thu thập dữ liệu cần thiết.
    5. Đưa qua risk guard.
    6. Gửi sang LLM.

### 2.3 LLM (`app/llm/`)

- Bao gồm:
  - Client kết nối Gemini API.
  - Hàm gọi LLM với:
    - System prompt (định nghĩa role: không đưa lời khuyên đầu tư trực tiếp).
    - User prompt.
    - Context (market data, news, portfolio).
  - Hỗ trợ:
    - Call thường (cho `/chat`).
    - Call streaming (cho `/stream`).

### 2.4 Services (`app/services/`)

- `stock_service`:
  - Kết nối Stock Market Data API.
  - Lấy giá, VN-Index, chỉ số cơ bản.
  - Tích hợp cache với Redis.
- `portfolio_service`:
  - Phân tích danh mục cơ bản (phân bổ, rủi ro tương đối).
- `news_service` / `rag_service`:
  - Lấy tin tức từ nguồn bên ngoài hoặc từ vector store.
  - Chuẩn bị context cho LLM.

### 2.5 RAG (`app/rag/`)

- Thành phần:
  - Module tạo embeddings.
  - Module lưu và truy vấn (vector store hoặc tạm thời là in-memory).
- Mục đích:
  - Bổ sung bối cảnh tin tức vào câu trả lời cho mã cổ phiếu.

### 2.6 Redis (`app/core/cache.py`)

- Dùng cho:
  - Cache market data theo TTL.
  - Lưu memory hội thoại ngắn hạn.
  - Rate limiting dựa trên IP hoặc user id.

---

## 3. Project structure đề xuất

```text
stock-chatbot/
│
├── app/
│   ├── main.py
│   ├── core/
│   │   ├── config.py
│   │   ├── cache.py
│   │   └── security.py
│   ├── api/
│   │   ├── v1/
│   │   │   ├── chat.py
│   │   │   └── health.py
│   ├── services/
│   │   ├── stock_service.py
│   │   ├── portfolio_service.py
│   │   └── news_service.py
│   ├── graph/
│   │   └── chat_graph.py
│   ├── tools/
│   │   ├── stock_tool.py
│   │   ├── news_tool.py
│   │   └── portfolio_tool.py
│   ├── rag/
│   │   └── engine.py
│   ├── llm/
│   │   └── gemini_client.py
│   └── schemas/
│       ├── chat.py
│       └── common.py
│
├── tests/
├── docker/
├── docs/
│   ├── requirements.md
│   └── architecture.md
├── requirements.txt
└── README.md
