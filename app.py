from flask import Flask, render_template, request, jsonify
import json
import os
import requests
import time

from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.server_api import ServerApi
from influxdb_client import Point, WritePrecision
from influxdb_client.client.exceptions import InfluxDBError

# Load .env once so scripts/* can read PG_DSN / MONGO_URI, etc.
load_dotenv(dotenv_path=".env")

# --- your DB functions (make sure pg_demo/mongo_demo use env vars) ---
from scripts.pg_demo import add_user, list_users
from scripts.mongo_demo import add_message, list_messages
from scripts.cassandra_demo import add_log, list_logs
from scripts.redis_demo import cache_user, get_user
from scripts.influx_demo import add_cpu, list_cpu
from scripts.neo4j_demo import add_friendship, list_friendships

app = Flask(__name__)

# -------- Home (HTMX UI) --------
@app.get("/")
def home():
    return render_template(
        "index.html",
        pg_rows=[], mongo_rows=[], cas_rows=[],
        redis_val=None, inf_rows=[], neo_rows=[]
    )

# -------- Postgres (cloud) --------
@app.post("/pg/add")
def pg_add():
    _ = add_user(request.form["name"], request.form["email"])
    rows = _safe(list_users)
    return _rows_div(rows, "pg")

@app.get("/pg/list")
def pg_list():
    rows = _safe(list_users)
    return _rows_div(rows, "pg")

# optional health/json endpoints
@app.get("/pg/health")
def pg_health():
    try:
        rows = list_users()
        return jsonify({"ok": True, "count": len(rows)})
    except Exception as e:
        return jsonify({"ok": False, "error": str(e)}), 500

@app.post("/mongo/add")
def mongo_add():
    data = request.get_json(silent=True) or request.form
    frm = data.get("from")
    to  = data.get("to")
    msg = data.get("msg")
    if not (frm and to and msg):
        return _rows_div({"error": "Missing from, to, or msg"}, "mongo"), 400
    _ = add_message(frm, to, msg)
    rows = _safe(list_messages)
    return _rows_div(rows, "mongo")

@app.get("/mongo/list") 
def mongo_list():
    rows = _safe(list_messages)
    return _rows_div(rows, "mongo")

@app.get("/mongo/health") 
def mongo_health():
    try:
        # Ensure env var exists
        uri = os.getenv("MONGO_URI")
        if not uri:
            return jsonify({"status": "error", "message": "Missing MONGO_URI env var"}), 500

        client = MongoClient(uri, server_api=ServerApi("1"))
        # The ismaster command is cheap and does not require auth.
        client.admin.command('ismaster')
        return jsonify({"status": "ok"}), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

# -------- Cassandra --------
# in app.py
@app.post("/cas/add")
def cas_add():
    data = request.get_json(silent=True) or request.form
    user_id = data.get("user_id")
    action  = data.get("action")
    if not (user_id and action):
        return _rows_div({"error":"Missing user_id or action"}, "cas"), 400
    _ = add_log(user_id, action)
    rows = _safe(list_logs)
    return _rows_div(rows, "cas")

@app.get("/cas/list")
def cas_list():
    rows = _safe(list_logs)
    return _rows_div(rows, "cas")

@app.get("/cas/health")
def cas_health():
    try:
        # Ensure env vars exist
        endpoint = os.getenv("ASTRA_DB_API_ENDPOINT")
        token = os.getenv("ASTRA_DB_APPLICATION_TOKEN")
        if not endpoint or not token:
            return jsonify({"status": "error", "message": "Missing Astra DB env vars"}), 500

        url = f"{endpoint.rstrip('/')}/api/rest/v2/schemas/keyspaces"
        r = requests.get(
            url,
            headers={"X-Cassandra-Token": token},
            timeout=5
        )

        if r.status_code == 200:
            return jsonify({"status": "ok", "data": r.json()}), 200
        else:
            return jsonify({"status": "error", "code": r.status_code, "body": r.text}), 500

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500
    
# -------- Redis (Cloud) --------
@app.post("/redis/add")
def redis_add():
    data = request.get_json(silent=True) or request.form
    uid = data.get("uid")
    name = data.get("name")
    ttl  = int(data.get("ttl", 60))
    if not (uid and name):
        return _rows_div({"error": "Missing uid or name"}, "redis"), 400
    res = cache_user(uid, name, ttl)
    return _rows_div(res, "redis")

@app.get("/redis/get")
def redis_get():
    uid = request.args.get("uid")
    if not uid:
        return _rows_div({"error": "Missing uid"}, "redis"), 400
    val = get_user(uid)
    return _rows_div(val, "redis")

@app.get("/redis/health")
def redis_health():
    try:
        from scripts.redis_demo import ping
        return ping()
    except Exception as e:
        return {"ok": False, "error": str(e)}, 500

# -------- InfluxDB --------
@app.post("/inf/add")
def inf_add():
    data = request.get_json(silent=True) or request.form
    value = float(data.get("value"))
    host  = data.get("host", "server01")
    _ = add_cpu(value, host)
    rows = _safe(list_cpu)
    return _rows_div(rows, "inf")

@app.get("/inf/list")
def inf_list():
    rows = _safe(list_cpu)
    return _rows_div(rows, "inf")

# Health check for InfluxDB
@app.get("/inf/health")
def inf_health():
    from scripts.influx_demo import _client, _write, ORG, BUCKET
    try:
        # 1) Basic reachability
        ok_ping = _client.ping()

        # 2) Can we see the bucket with this token?
        b = _client.buckets_api().find_bucket_by_name(BUCKET)
        bucket_ok = b is not None

        # 3) Can we write a tiny test point?
        test = Point("health").tag("host", "app").field("ok", 1).time(time.time_ns(), WritePrecision.NS)
        _write.write(bucket=BUCKET, org=ORG, record=test)
        wrote = True

        return {"status": "ok", "ping": ok_ping, "bucket_ok": bucket_ok, "wrote": wrote, "org": ORG, "bucket": BUCKET}
    except InfluxDBError as e:
        return {"status": "error", "type": "InfluxDBError", "message": str(e)}, 500
    except Exception as e:
        return {"status": "error", "message": str(e)}, 500

# -------- Neo4j --------
@app.post("/neo/add")
def neo_add():
    from scripts.neo4j_demo import add_friendship, list_friendships
    data = request.get_json(silent=True) or request.form
    a = data.get("a"); b = data.get("b")
    if not a or not b:
        return _rows_div({"error":"need a & b"}, "neo"), 400
    _ = add_friendship(a, b)
    rows = _safe(list_friendships)
    return _rows_div(rows, "neo")

@app.get("/neo/list")
def neo_list():
    from scripts.neo4j_demo import list_friendships
    rows = _safe(list_friendships)
    return _rows_div(rows, "neo")

@app.get("/neo/health")
def neo_health():
    from scripts.neo4j_demo import health
    try:
        return health()
    except Exception as e:
        return {"status":"error","message":str(e)}, 500

# -------- helpers --------
def _safe(fn):
    try:
        return fn()
    except Exception as e:
        return {"error": str(e)}

def _rows_div(rows, prefix):
    body = json.dumps(rows, default=str, indent=2)
    return f"<pre id='{prefix}-rows'>{body}</pre>"

if __name__ == "__main__":
    app.run(debug=True)
