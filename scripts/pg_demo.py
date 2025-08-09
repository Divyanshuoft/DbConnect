import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

def _conn():
    return psycopg2.connect(os.environ["PG_DSN"])

def add_user(name, email):
    with _conn() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "CREATE TABLE IF NOT EXISTS users (id SERIAL PRIMARY KEY, name TEXT, email TEXT)"
            )
            cur.execute("INSERT INTO users (name, email) VALUES (%s, %s)", (name, email))
    print(f"Added user: {name}, {email}")

def list_users():
    with _conn() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT id, name, email FROM users")
            return cur.fetchall()
