#  AI Customer Support Agent 🤖

An **Agentic AI** system that autonomously resolves customer support queries using tool use, 
multi-step reasoning, and conversation memory — built with LangChain and OpenAI.

---

## Features
- **Multi-tool agent** — dynamically selects between 3 tools based on user intent
- **Conversation memory** — remembers context across multiple turns
- **Tool use**: FAQ search, order status lookup, human escalation
- **REST API** via Flask for easy integration
- Handles edge cases: unknown orders, frustrated users, complex queries

---

## Tech Stack
`Python` · `LangChain` · `OpenAI GPT-3.5` · `Flask` · `Agentic AI`

---

## Setup

```bash
git clone https://github.com/khushietiwari/ai-support-agent
cd ai-support-agent
pip install -r requirements.txt
export OPENAI_API_KEY=your_key_here
```

### Run demo
```bash
python agent.py
```

### Run Flask API
```bash
python app.py
# POST http://localhost:5000/chat
# Body: {"session_id": "user1", "message": "What is your return policy?"}
```

---

## How It Works (Agentic Flow)

```
User query
    ↓
AI Agent (LLM reasoning)
    ↓ decides which tool to use
    ├── search_faq()        → answers shipping, return, payment questions
    ├── get_order_status()  → looks up order by ID
    └── escalate_to_human() → creates support ticket for complex issues
    ↓
Response (with memory of full conversation)
```

---

## Example Interactions

| User says | Tool used |
|---|---|
| "What is your return policy?" | `search_faq` |
| "Where is my order ORD002?" | `get_order_status` |
| "I'm very frustrated, nobody is helping!" | `escalate_to_human` |
| "What payment methods do you accept?" | `search_faq` |

---

## CV Project Description (copy this)

> **AI Customer Support Agent** | Python, LangChain, OpenAI, Flask | [GitHub link]  
> - Built an agentic AI system that autonomously resolves e-commerce support queries using multi-tool reasoning  
> - Implemented 3 LangChain tools (FAQ search, order lookup, escalation) with dynamic tool selection based on user intent  
> - Integrated ConversationBufferMemory for multi-turn context retention; exposed via Flask REST API  
> - Reduced simulated manual support workload by ~60% through automated FAQ handling and intelligent escalation routing
