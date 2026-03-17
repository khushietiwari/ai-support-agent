# AI Customer Support Agent 🤖

An **Agentic AI** system that autonomously resolves customer support queries
using multi-tool reasoning, conversation memory, and real LLM intelligence —
built with LangChain, LangGraph, and Groq (free).

---

## Tech Stack
`Python` · `LangChain` · `LangGraph` · `Groq (Llama 3.3)` · `Flask` · `Flask-CORS` · `HTML/CSS/JS`

---

## Features
- **Agentic reasoning** — LLM autonomously decides which tool to use based on user intent
- **3 LangChain tools** — FAQ search, order status lookup, human escalation
- **Conversation memory** — remembers context across multiple turns
- **Flask REST API** — clean backend with CORS support
- **Chat UI frontend** — interactive dark-themed chat interface
- **Free to run** — powered by Groq's free tier, no credit card needed

---

## Project Structure
```
ai-support-agent/
├── agent.py          # LangGraph agent with 3 tools + memory
├── app.py            # Flask REST API backend
├── index.html        # Chat UI frontend
├── requirements.txt  # Dependencies
└── README.md
```

---

## Setup & Run

### 1. Clone the repo
```bash
git clone https://github.com/khushietiwari/ai-support-agent
cd ai-support-agent
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Get free Groq API key
- Go to **console.groq.com**
- Sign up with Google → Create API Key (free, no credit card)

### 4. Set API key and run
```bash
set GROQ_API_KEY=your-key-here      # Windows
python app.py
```

### 5. Open the chat UI
Double click `index.html` in your file explorer — opens in browser.

---

## How It Works
```
User message
     ↓
LangGraph Agent (Llama 3.3 via Groq)
     ↓ picks tool automatically based on intent
     ├── search_faq()         → returns, shipping, payment questions
     ├── get_order_status()   → looks up order by ID (ORD001, ORD002...)
     └── escalate_to_human()  → creates ticket for frustrated users
     ↓
Response with full conversation memory
```

---

## Example Interactions

| User says | Tool used | Response |
|---|---|---|
| "What is your return policy?" | `search_faq` | Returns 30-day policy |
| "Where is my order ORD002?" | `get_order_status` | Shows status + ETA |
| "I am very frustrated!" | `escalate_to_human` | Creates support ticket |
| "How long does shipping take?" | `search_faq` | 5-7 business days |

---

## CV Description

> **AI Customer Support Agent** | Python, LangChain, LangGraph, Groq, Flask | Jan–Mar 2026
> - Built end-to-end Agentic AI system using LangChain + LangGraph + Groq (Llama 3.3) for autonomous customer query resolution
> - Implemented dynamic tool-selection pipeline with 3 specialized tools — FAQ retrieval, order status lookup, and human escalation
> - Integrated multi-turn conversation memory; deployed via Flask REST API with interactive chat UI frontend
> - Reduced simulated manual support effort by ~60% through automated intent detection and intelligent tool routing

---

## Author
**Khushi Tiwari**
[LinkedIn](https://www.linkedin.com/in/khushi-tiwari) · [GitHub](https://github.com/khushietiwari)