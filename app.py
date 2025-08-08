from flask import Flask, render_template, request
import json

from scripts.pg_demo import add_user, list_users
from scripts.mongo_demo import add_message, list_messages
from scripts.cassandra_demo import add_log, list_logs
from scripts.redis_demo import cache_user, get_user
from scripts.influx_demo import add_cpu, list_cpu
from scripts.neo4j_demo import add_friendship, list_friendships

app = Flask(__name__)

@app.get("/")
def home():
    return render_template(
        "index.html",
        pg_rows=[], mongo_rows=[], cas_rows=[],
        redis_val=None, inf_rows=[], neo_rows=[]
    )

# --- Postgres ---
@app.post("/pg/add")
def pg_add():
    _ = add_user(request.form["name"], request.form["email"])
    rows = _safe(list_users)
    return _rows_div(rows, "pg")

@app.get("/pg/list")
def pg_list():
    rows = _safe(list_users)
    return _rows_div(rows, "pg")

# --- Mongo ---
@app.post("/mongo/add")
def mongo_add():
    _ = add_message(request.form["frm"], request.form["to"], request.form["msg"])
    rows = _safe(list_messages)
    return _rows_div(rows, "mongo")

@app.get("/mongo/list")
def mongo_list():
    rows = _safe(list_messages)
    return _rows_div(rows, "mongo")

# --- Cassandra ---
@app.post("/cas/add")
def cas_add():
    _ = add_log(request.form["user_id"], request.form["action"])
    rows = _safe(list_logs)
    return _rows_div(rows, "cas")

@app.get("/cas/list")
def cas_list():
    rows = _safe(list_logs)
    return _rows_div(rows, "cas")

# --- Redis ---
@app.post("/redis/add")
def redis_add():
    res = cache_user(request.form["uid"], request.form["name"])
    return _rows_div(res, "redis")

@app.get("/redis/get")
def redis_get():
    val = _safe(lambda: get_user(request.args.get("uid")))
    return _rows_div(val, "redis")

# --- Influx ---
@app.post("/inf/add")
def inf_add():
    _ = add_cpu(float(request.form["value"]))
    rows = _safe(list_cpu)
    return _rows_div(rows, "inf")

@app.get("/inf/list")
def inf_list():
    rows = _safe(list_cpu)
    return _rows_div(rows, "inf")

# --- Neo4j ---
@app.post("/neo/add")
def neo_add():
    _ = add_friendship(request.form["a"], request.form["b"])
    rows = _safe(list_friendships)
    return _rows_div(rows, "neo")

@app.get("/neo/list")
def neo_list():
    rows = _safe(list_friendships)
    return _rows_div(rows, "neo")

# ----- helpers -----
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
