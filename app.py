"""
Flask API for AI Support Agent (powered by Groq - free)
Run: python app.py
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from agent import build_agent, chat
import os

app = Flask(__name__)
CORS(app)

# Store agent and history per session
sessions = {}

def get_session(session_id: str):
    if session_id not in sessions:
        api_key = os.getenv("GROQ_API_KEY", "your-groq-api-key-here")
        agent = build_agent(api_key)
        sessions[session_id] = {"agent": agent, "history": []}
    return sessions[session_id]


@app.route("/chat", methods=["POST"])
def chat_endpoint():
    data = request.get_json()
    if not data or "message" not in data:
        return jsonify({"error": "message field is required"}), 400

    session_id = data.get("session_id", "default")
    user_message = data["message"]

    try:
        session = get_session(session_id)
        reply, updated_history = chat(session["agent"], user_message, session["history"])
        sessions[session_id]["history"] = updated_history
        return jsonify({"response": reply, "session_id": session_id})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "llm": "Groq/Llama3"})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
