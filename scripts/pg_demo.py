import psycopg2, os

def _conn():
    return psycopg2.connect(
        host="localhost", port=5432,
        user=os.getenv("POSTGRES_USER","postgres"),
        password=os.getenv("POSTGRES_PASSWORD","pass"),
        dbname=os.getenv("POSTGRES_DB","postgres")
    )

def add_user(name, email):
    with _conn() as conn, conn.cursor() as cur:
        cur.execute("CREATE TABLE IF NOT EXISTS users(id SERIAL PRIMARY KEY, name TEXT, email TEXT)")
        cur.execute("INSERT INTO users(name,email) VALUES (%s,%s) RETURNING id", (name, email))
        new_id = cur.fetchone()[0]
    return {"id": new_id, "name": name, "email": email}

def list_users():
    with _conn() as conn, conn.cursor() as cur:
        cur.execute("SELECT id,name,email FROM users ORDER BY id")
        rows = cur.fetchall()
    return [{"id": r[0], "name": r[1], "email": r[2]} for r in rows]
