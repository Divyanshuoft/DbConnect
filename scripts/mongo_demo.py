from pymongo import MongoClient
client = MongoClient("mongodb://localhost:27017")
coll = client.demo.messages

def add_message(fr, to, msg):
    res = coll.insert_one({"from": fr, "to": to, "msg": msg})
    return {"inserted_id": str(res.inserted_id)}

def list_messages():
    return [ {k: v for k, v in d.items() if k != "_id"} | {"_id": str(d["_id"])} for d in coll.find() ]
