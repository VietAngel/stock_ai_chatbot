# 📈 Stock Market AI Chatbot

Production-ready AI chatbot for stock market analysis built with:

- ⚡ FastAPI
- 🧠 LangGraph
- 🤖 Gemini (Google LLM)
- 📊 Real-time Market Data API
- 🔎 RAG (Financial News Retrieval)
- 🧰 Redis (Caching + Memory)
- 🐳 Docker-ready

---

## 🚀 Overview

Stock Market AI Chatbot is a scalable backend system designed to:

- Analyze stock market trends
- Provide contextual stock insights
- Retrieve financial news via RAG
- Perform portfolio analysis
- Stream responses in real-time
- Maintain conversation memory

This project is built with production architecture in mind.

---

## 🏗 Architecture

```
Client (Web/Mobile)
        ↓
     Nginx
        ↓
    FastAPI
        ↓
    LangGraph (Orchestration)
        ↓
 ┌───────────────┬──────────────┬─────────────┐
 │ Gemini LLM    │ Stock API    │ RAG Engine  │
 └───────────────┴──────────────┴─────────────┘
        ↓
      Redis
```

---

## 📦 Project Structure

```
stock-chatbot/
│
├── app/
│   ├── main.py
│   ├── core/
│   ├── api/
│   ├── services/
│   ├── graph/
│   ├── tools/
│   ├── rag/
│   ├── llm/
│   └── schemas/
│
├── tests/
├── docker/
├── requirements.txt
└── README.md
```

---

## ✨ Features

### ✅ AI-Powered Analysis
- Stock overview
- Technical & fundamental insights
- News-based sentiment analysis

### ✅ LangGraph Orchestration
- Intent classification
- Intelligent routing
- Tool calling
- Risk guard layer

### ✅ RAG (Retrieval-Augmented Generation)
- Financial news embedding
- Context injection into LLM

### ✅ Redis Caching
- Market data caching
- User session memory
- Rate limiting

### ✅ Real-Time Streaming
- WebSocket support
- Token streaming responses

### ✅ Production Ready
- Async architecture
- Docker support
- Structured logging
- Horizontal scaling

---

## 🛠 Installation

### 1️⃣ Clone repository

```bash
git clone https://github.com/yourusername/stock-chatbot.git
cd stock-chatbot
```

---

### 2️⃣ Create virtual environment

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

---

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Setup environment variables

Create `.env` file:

```env
GEMINI_API_KEY=your_gemini_key
REDIS_HOST=localhost
REDIS_PORT=6379
```

---

### 5️⃣ Run locally

```bash
uvicorn app.main:app --reload
```

Open:

```
http://localhost:8000/docs
```

---

## 🐳 Docker Deployment

### Build & Run

```bash
docker-compose up --build
```

---

## 🔐 Security

- JWT authentication
- Rate limiting (Redis)
- Prompt injection protection
- No financial guarantee responses
- API keys stored server-side only

---

## 🧠 Chat Flow

1. User sends question
2. Intent classification
3. Routing decision
4. Market data retrieval
5. RAG news retrieval
6. LLM analysis
7. Risk disclaimer injection
8. Final response

---

## 📊 Caching Strategy

| Data Type | TTL |
|------------|------|
| VN-Index | 60s |
| Stock Price | 30s |
| Financial Reports | 1 day |
| News | 10 min |

---

## 📡 API Endpoints

### POST `/chat`
Standard response mode

### WS `/stream`
Streaming response mode

### GET `/health`
Health check

---

## 🧪 Testing

```bash
pytest
```

---

## 📈 Roadmap

- [ ] Multi-agent architecture
- [ ] Portfolio risk scoring
- [ ] Advanced technical indicator tools
- [ ] PostgreSQL chat history storage
- [ ] Prometheus monitoring
- [ ] CI/CD pipeline
- [ ] Kubernetes deployment

---

## ⚠ Disclaimer

This application does **not** provide financial advice.

All responses are for informational purposes only.

Always consult a licensed financial advisor before making investment decisions.

---

## 🤝 Contributing

We welcome contributions!

### Steps:

1. Fork the repo
2. Create feature branch
3. Commit changes
4. Open Pull Request

---

## 📝 License

MIT License

---

## ⭐ Support

If you find this project useful:

- Star the repository
- Share with others
- Open issues for suggestions

---

## 👨‍💻 Author

Built with ❤️ using FastAPI, LangGraph & Gemini.

---
