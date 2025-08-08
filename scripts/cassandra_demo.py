from cassandra.cluster import Cluster
from cassandra.query import SimpleStatement

def _session():
    cl = Cluster(["127.0.0.1"])
    se = cl.connect()
    se.execute("CREATE KEYSPACE IF NOT EXISTS demo WITH replication = {'class':'SimpleStrategy','replication_factor':1};")
    se.set_keyspace("demo")
    se.execute("""
        CREATE TABLE IF NOT EXISTS logs(
          user_id text, action text, time timestamp,
          PRIMARY KEY(user_id, time)
        ) WITH CLUSTERING ORDER BY (time DESC);
    """)
    return cl, se

def add_log(user_id, action):
    cl, se = _session()
    se.execute("INSERT INTO logs(user_id, action, time) VALUES (%s,%s,toTimestamp(now()))", (user_id, action))
    cl.shutdown()
    return {"ok": True}

def list_logs():
    cl, se = _session()
    rows = se.execute(SimpleStatement("SELECT user_id, action, time FROM logs LIMIT 10"))
    out = [{"user_id": r.user_id, "action": r.action, "time": r.time} for r in rows]
    cl.shutdown()
    return out
