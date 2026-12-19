import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

mongo_client = MongoClient(os.getenv("MONGODB_URI"))
db = mongo_client["gemini_agent_db"]
order_collection = db["orders"]
tickets_collection = db["tickets"]
chats_collection = db["chats"]


