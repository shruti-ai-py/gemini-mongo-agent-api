import os
from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from google import genai
from google.genai import types 
from database import chats_collection
from tools import get_order_status,create_ticket

load_dotenv()

app = FastAPI()

client = genai.Client(api_key = os.getenv("GEMINI_API_KEY") )

class ChatResuest(BaseModel):
    session_id:str
    message:str

@app.post("/chat")
def chat(request:ChatResuest):

    # Find the chat collection by session id
    chats_collection.find({"session_id":request.session_id},{"_id":0})

    user_dict = {
        "session_id": request.session_id ,
        "role": "user",
        "reply" : request.message
    }

    chats_collection.insert_one(user_dict)

    history = list(chats_collection.find({"session_id":request.session_id},{"_id":0}))
    combined_prompt = (f"Previous chat history: {history} \nUser: {request.message}")

    response = client.models.generate_content(
                    model = "gemini-3.5-flash-lite" ,
                    contents = combined_prompt ,
                    config = types.GenerateContentConfig(tools=[get_order_status,create_ticket])
                    )

    agent_dict = {
        "session_id" : request.session_id,
        "role" : "model",
        "reply": response.text
    }

    chats_collection.insert_one(agent_dict)

    return {"session_id":request.session_id, "reply":response.text}

@app.get("/get_chat")
def get_chat():
    return {
        "message" : "The Agent API is Running"
    }

