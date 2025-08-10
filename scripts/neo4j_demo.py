import os
from dotenv import load_dotenv
from neo4j import GraphDatabase

load_dotenv(dotenv_path=".env")

URI  = os.environ["NEO4J_URI"]     # neo4j+s://... (Aura) or bolt://localhost:7687
USER = os.environ["NEO4J_USER"]
PASS = os.environ["NEO4J_PASS"]

_driver = GraphDatabase.driver(URI, auth=(USER, PASS))

# optional: a uniqueness constraint to avoid duplicate users by name
def _ensure_schema():
    with _driver.session() as s:
        s.run("CREATE CONSTRAINT IF NOT EXISTS FOR (u:User) REQUIRE u.name IS UNIQUE")

def add_friendship(a: str, b: str):
    _ensure_schema()
    cypher = """
    MERGE (a:User {name:$a})
    MERGE (b:User {name:$b})
    MERGE (a)-[:FRIENDS_WITH]->(b)
    RETURN a.name AS a, b.name AS b
    """
    with _driver.session() as s:
        rec = s.run(cypher, a=a, b=b).single()
        return {"a": rec["a"], "b": rec["b"]}

def list_friendships(limit: int = 25):
    cypher = """
    MATCH (a:User)-[:FRIENDS_WITH]->(b:User)
    RETURN a.name AS a, b.name AS b
    ORDER BY a.name, b.name
    LIMIT $limit
    """
    with _driver.session() as s:
        return [{"a": r["a"], "b": r["b"]} for r in s.run(cypher, limit=limit)]

def health():
    with _driver.session() as s:
        v = s.run("RETURN 1 AS ok").single()["ok"]
        return {"status": "ok" if v == 1 else "fail"}
