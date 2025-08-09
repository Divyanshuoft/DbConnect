from pymongo import MongoClient
from pymongo.server_api import ServerApi
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path=".env")  # load env from project root

MONGO_URI = os.environ["MONGO_URI"]  # raises if missing
client = MongoClient(MONGO_URI, server_api=ServerApi("1"))
db = client.db_lab
coll = db.messages

def add_message(frm, to, msg):
    res = coll.insert_one({"from": frm, "to": to, "msg": msg})
    return {"inserted_id": str(res.inserted_id)}

def list_messages():
    return [
        {"_id": str(doc["_id"]), "from": doc.get("from"), "to": doc.get("to"), "msg": doc.get("msg")}
        for doc in coll.find().sort("_id", -1).limit(50)
    ]
