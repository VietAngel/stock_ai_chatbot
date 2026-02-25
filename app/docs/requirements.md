# Stock Market AI Chatbot – Requirements

## 1. Mục tiêu hệ thống

Hệ thống chatbot phân tích thị trường chứng khoán, cho phép người dùng:
- Hỏi về xu hướng thị trường, cổ phiếu cụ thể.
- Nhận phân tích kỹ thuật và cơ bản ở mức tổng quan.
- Xem tin tức liên quan đến mã cổ phiếu (RAG).
- Nhận phân tích danh mục cơ bản.
- Nhận câu trả lời dạng streaming thời gian thực.

---

## 2. Phạm vi

- Backend API dùng FastAPI.
- Không xây frontend trong scope tài liệu này (client có thể là web/mobile bất kỳ).
- Dữ liệu:
  - Market data từ Stock Market Data API bên thứ ba.
  - Tin tức tài chính để làm RAG.
- Triển khai:
  - Chạy local bằng Uvicorn.
  - Chạy bằng Docker / docker-compose.

---

## 3. Yêu cầu chức năng (Functional Requirements)

### 3.1 Chat API

- Endpoint: `POST /chat`
- Mô tả: Nhận câu hỏi của người dùng và trả về câu trả lời hoàn chỉnh.
- Yêu cầu:
  - Input chứa `message` và optional `portfolio` hoặc `ticker`.
  - Gọi LangGraph để:
    - Phân loại intent (overview, technical, news, portfolio, etc.).
    - Quyết định tool nào cần gọi (LLM, Stock API, RAG).
    - Áp dụng lớp risk guard (không đưa lời khuyên đầu tư trực tiếp).
  - Gọi LLM (Gemini) để tạo câu trả lời cuối.
  - Thêm đoạn **disclaimer** vào câu trả lời.

### 3.2 Streaming Chat API

- Endpoint: `WS /stream`
- Mô tả: Trả về câu trả lời dạng token streaming qua WebSocket.
- Yêu cầu:
  - Hỗ trợ kết nối WebSocket.
  - Stream từng phần output từ LLM ra client.
  - Giữ nguyên logic LangGraph như `/chat`, chỉ khác cơ chế trả về.

### 3.3 Health Check

- Endpoint: `GET /health`
- Mô tả: Kiểm tra tình trạng hệ thống.
- Yêu cầu:
  - Trả về trạng thái OK khi:
    - FastAPI chạy.
    - Kết nối Redis thành công (có thể dưới dạng optional check).
  - Có thể trả thêm thông tin version build.

### 3.4 RAG – Tin tức tài chính

- Mục đích:
  - Nhúng (embed) tin tức tài chính.
  - Truy vấn theo mã cổ phiếu hoặc chủ đề.
- Yêu cầu:
  - Module riêng trong `app/rag/`.
  - Có chức năng:
    - Tạo embeddings từ news.
    - Lưu trữ / truy vấn (tạm thời có thể mock hoặc sử dụng vector store về sau).
  - Inject context vào prompt gửi cho LLM.

### 3.5 Caching & Session Memory

- Sử dụng Redis cho:
  - Cache dữ liệu thị trường:
    - VN-Index: TTL 60s.
    - Stock Price: TTL 30s.
    - Financial Reports: TTL 1 ngày.
    - News: TTL 10 phút.
  - Lưu session memory cuộc hội thoại ngắn hạn.
  - Thực hiện rate limiting theo IP hoặc API key.

---

## 4. Yêu cầu phi chức năng (Non-functional Requirements)

### 4.1 Hiệu năng

- API `/chat` phải phản hồi trong vòng X giây cho câu hỏi thông thường (không tính độ trễ LLM nếu outside control).
- Streaming `/stream` phải gửi token đầu tiên trong thời gian ngắn (ví dụ < 2s sau khi request).

### 4.2 Bảo mật

- JWT Authentication cho các endpoint chính.
- Rate limiting dùng Redis.
- Bảo vệ khỏi prompt injection ở lớp LangGraph:
  - Validate input.
  - Loại bỏ hoặc cảnh báo khi user cố ép hệ thống làm việc ngoài scope.
- API keys (Gemini, Stock API) chỉ lưu ở server-side, qua biến môi trường.

### 4.3 Khả năng mở rộng

- Thiết kế theo hướng micro-service friendly:
  - Ngăn xếp: Nginx → FastAPI → LangGraph → (LLM, Stock API, RAG) → Redis.
- Hỗ trợ scaling ngang (nhiều instance FastAPI).
- Docker-ready, sau này có thể triển khai Kubernetes.

---

## 5. Yêu cầu môi trường và cấu hình

### 5.1 Biến môi trường

- `GEMINI_API_KEY` – API key cho Gemini LLM.
- `REDIS_HOST` – host của Redis.
- `REDIS_PORT` – port của Redis.
- (Tuỳ chọn) `STOCK_API_KEY` – nếu Stock API yêu cầu key.
- (Tuỳ chọn) `JWT_SECRET`, `JWT_ALGORITHM`.

### 5.2 Phụ thuộc hệ thống

- Python 3.10+ (tuỳ bạn chọn).
- Redis server.
- Docker & docker-compose (nếu chạy bằng Docker).
- Kết nối Internet tới:
  - Gemini API.
  - Stock Market Data API.
  - Nguồn tin tức (RSS/API) nếu dùng.

---

## 6. Roadmap triển khai

- Giai đoạn 1:
  - Xây khung FastAPI + endpoints `/chat`, `/stream`, `/health`.
  - Tích hợp Gemini.
  - Mock Stock API và RAG.
- Giai đoạn 2:
  - Tích hợp thật Stock API.
  - Xây RAG cơ bản cho tin tức.
  - Thêm Redis cho cache & memory.
- Giai đoạn 3:
  - Thêm JWT auth, rate limiting.
  - Logging, monitoring (Prometheus về sau).
  - CI/CD, Docker tối ưu.

