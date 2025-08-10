# scripts/cassandra_demo.py
import os, time, json, requests
from dotenv import load_dotenv
load_dotenv(dotenv_path=".env")

ASTRA = os.environ["ASTRA_DB_API_ENDPOINT"].rstrip("/")
TOKEN = os.environ["ASTRA_DB_APPLICATION_TOKEN"]
KEYSPACE = os.getenv("ASTRA_KEYSPACE", "default_keyspace")  # <-- read env
TABLE    = "logs"

H = {"X-Cassandra-Token": TOKEN, "Content-Type": "application/json"}

def _raise(r):
    try:
        r.raise_for_status()
    except requests.HTTPError as e:
        # show server reason to debug quickly
        raise RuntimeError(f"{r.status_code}: {r.text}") from e

def _ensure_table():
    # check if table exists in the *selected* keyspace
    info = requests.get(f"{ASTRA}/api/rest/v2/schemas/keyspaces/{KEYSPACE}/tables/{TABLE}",
                        headers=H, timeout=10)
    if info.status_code == 404:
        body = {
            "name": TABLE,
            "ifNotExists": True,
            "columnDefinitions": [
                {"name": "bucket", "typeDefinition": "text"},
                {"name": "time",   "typeDefinition": "timestamp"},
                {"name": "user_id","typeDefinition": "text"},
                {"name": "action", "typeDefinition": "text"}
            ],
            "primaryKey": {"partitionKey": ["bucket"], "clusteringKey": ["time"]},
            "tableOptions": {
                "clusteringExpression": [{"column": "time", "order": "DESC"}]
            }
        }
        cr = requests.post(f"{ASTRA}/api/rest/v2/schemas/keyspaces/{KEYSPACE}/tables",
                           headers=H, data=json.dumps(body), timeout=10)
        _raise(cr)

def add_log(user_id: str, action: str):
    _ensure_table()
    url = f"{ASTRA}/api/rest/v2/keyspaces/{KEYSPACE}/{TABLE}"
    doc = {
        "bucket": "all",
        "time": int(time.time() * 1000),  # ms; Astra accepts ms epoch
        "user_id": user_id,
        "action": action
    }
    r = requests.post(url, headers=H, data=json.dumps(doc), timeout=10)
    _raise(r)
    return {"ok": True, **doc}

def list_logs(limit: int = 20):
    _ensure_table()
    where = requests.utils.quote(json.dumps({"bucket": {"$eq": "all"}}))
    url = f"{ASTRA}/api/rest/v2/keyspaces/{KEYSPACE}/{TABLE}?page-size={limit}&where={where}"
    r = requests.get(url, headers=H, timeout=10)
    _raise(r)
    items = r.json().get("data", [])
    items.sort(key=lambda x: x.get("time", 0), reverse=True)
    return items
