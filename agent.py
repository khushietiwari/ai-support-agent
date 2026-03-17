"""
AI Customer Support Agent - Agentic AI Project
Uses LangChain + LangGraph + Groq (free)
Compatible with langchain >= 1.0
"""

from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from langgraph.prebuilt import create_react_agent
import random
import os

# ─────────────────────────────────────────────
# TOOLS
# ─────────────────────────────────────────────

FAQ_KB = {
    "return":   "You can return any item within 30 days of purchase. Visit the Returns page and enter your order number.",
    "shipping": "Standard shipping takes 5-7 business days. Express shipping (2-3 days) is available at checkout.",
    "refund":   "Refunds are processed within 5-7 business days after we receive your returned item.",
    "warranty": "All electronics come with a 1-year manufacturer warranty.",
    "payment":  "We accept Visa, Mastercard, UPI, PayPal, and Net Banking.",
    "cancel":   "You can cancel an order within 1 hour of placing it.",
}

MOCK_ORDERS = {
    "ORD001": {"status": "Shipped",    "item": "Wireless Headphones", "eta": "2 days"},
    "ORD002": {"status": "Processing", "item": "Laptop Stand",        "eta": "5 days"},
    "ORD003": {"status": "Delivered",  "item": "USB-C Hub",           "eta": "Delivered on March 14"},
    "ORD004": {"status": "Cancelled",  "item": "Phone Case",          "eta": "N/A"},
}


@tool
def search_faq(query: str) -> str:
    """Search the FAQ knowledge base for answers about returns, shipping,
    refunds, warranty, payment, or cancellations."""
    query_lower = query.lower()
    for keyword, answer in FAQ_KB.items():
        if keyword in query_lower:
            return f"FAQ Answer: {answer}"
    return "No direct FAQ match found. Please escalate to human support."


@tool
def get_order_status(order_id: str) -> str:
    """Fetch the current status of a customer order using their order ID.
    Order IDs follow the format ORD followed by numbers e.g. ORD001."""
    order_id = order_id.strip().upper()
    if order_id in MOCK_ORDERS:
        o = MOCK_ORDERS[order_id]
        return f"Order {order_id}: {o['item']} | Status: {o['status']} | ETA: {o['eta']}"
    return f"Order ID '{order_id}' not found. Please verify the order number."


@tool
def escalate_to_human(reason: str) -> str:
    """Escalate a complex or unresolved issue to a human support agent.
    Use when customer is frustrated or issue cannot be resolved."""
    ticket_id = f"TKT{random.randint(10000, 99999)}"
    return (
        f"Issue escalated. Ticket ID: {ticket_id}. "
        f"Reason: {reason}. "
        f"A human agent will contact you within 2-4 business hours."
    )


# ─────────────────────────────────────────────
# AGENT SETUP
# ─────────────────────────────────────────────

SYSTEM_PROMPT = """You are a helpful and polite AI customer support agent for an e-commerce platform.
Your goal is to resolve customer issues efficiently.

Guidelines:
- Always greet the customer warmly on first message
- Use the search_faq tool for general questions about returns, shipping, payment etc.
- Use the get_order_status tool when a customer provides an order ID like ORD001
- Use escalate_to_human when an issue is complex or the customer is upset or frustrated
- Keep responses concise and friendly"""


def build_agent(groq_api_key: str):
    llm = ChatGroq(
        model="llama3-8b-8192",
        temperature=0,
        api_key=groq_api_key,
    )
    tools = [search_faq, get_order_status, escalate_to_human]
    agent = create_react_agent(llm, tools)
    return agent


def chat(agent, message: str, history: list) -> tuple:
    """Send a message and get a response. Returns (reply, updated_history)"""
    history.append(HumanMessage(content=message))
    messages = [SystemMessage(content=SYSTEM_PROMPT)] + history
    result = agent.invoke({"messages": messages})
    reply = result["messages"][-1].content
    history.append(AIMessage(content=reply))
    return reply, history


# ─────────────────────────────────────────────
# DEMO RUNNER
# ─────────────────────────────────────────────

if __name__ == "__main__":
    api_key = os.getenv("GROQ_API_KEY", "your-groq-api-key-here")
    print("\n" + "="*55)
    print("   AI Customer Support Agent - Demo")
    print("="*55)

    agent = build_agent(api_key)
    history = []

    test_msgs = [
        "Hi! What is your return policy?",
        "Can you check my order ORD002?",
        "I have been waiting 3 weeks and nobody is helping. I am very frustrated!",
    ]

    for msg in test_msgs:
        print(f"\nUser: {msg}")
        reply, history = chat(agent, msg, history)
        print(f"Agent: {reply}")
        print("-" * 45)
