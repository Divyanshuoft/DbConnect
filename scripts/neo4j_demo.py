from neo4j import GraphDatabase
import time

def _driver():
    uri = "bolt://localhost:7687"
    auth = ("neo4j", "test1234")  # <- your password
    last = None
    for _ in range(30):
        try:
            drv = GraphDatabase.driver(uri, auth=auth)
            with drv.session() as s:
                s.run("RETURN 1").consume()
            return drv
        except Exception as e:
            last = e
            time.sleep(2)
    raise RuntimeError(f"Neo4j not ready: {last}")

def add_friendship(a, b):
    with _driver().session() as s:
        s.run("""MERGE (a:User {name:$a}) MERGE (b:User {name:$b})
                 MERGE (a)-[:FRIENDS_WITH]->(b)""", a=a, b=b)
    return {"ok": True, "a": a, "b": b}

def list_friendships():
    with _driver().session() as s:
        res = s.run("""MATCH (a:User)-[:FRIENDS_WITH]->(b:User)
                       RETURN a.name AS a, b.name AS b LIMIT 10""")
        return [{"a": r["a"], "b": r["b"]} for r in res]
