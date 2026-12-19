Gemini MongoDB Tool-Calling Agent API

A stateful customer-support backend built with FastAPI, MongoDB Atlas, and the Google Gemini SDK (google-genai). The agent uses Gemini function calling to query live order records, create timestamped support tickets, and maintain multi-turn conversation memory isolated by session_id.

Features

• Autonomous Tool Calling: Exposes typed Python functions (get_order_status and create_ticket) with docstrings so Gemini decides when to query or write to MongoDB Atlas.
• Persistent Session Memory: Stores and retrieves conversation turns per session_id in MongoDB (chats collection), enabling multi-turn follow-ups without repeating context.
• Timestamped Ticket Creation: Logs customer issues with UTC ISO-8601 timestamps into MongoDB (tickets collection).
• Interactive Swagger UI: Testable out of the box at /docs.

Tech Stack

• Backend: Python, FastAPI, Pydantic, Uvicorn
• AI / LLM: Google Gemini (gemini-3.5-flash-lite via google-genai)
• Database: MongoDB Atlas (pymongo)
• Deployment: Render

API Endpoints

• GET /get_chat (or GET /) — Health check confirming the agent API is running.
• POST /chat — Accepts {"session_id": "demo-1", "message": "Where is my order 101?"}, loads session history, executes Gemini tool calls against MongoDB, saves the turn, and returns the agent's reply.

Local Setup

1. Clone the repository and create a virtual environment:bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
Use code with caution.
2. Create a .env file with:env
GEMINI_API_KEY=your_gemini_api_key
MONGODB_URI=your_mongodb_atlas_connection_string
Use code with caution.
3. Start the server:bash
uvicorn main:app --reload
Use code with caution.
Open http://127.0.0.1:8000/docs to test.
