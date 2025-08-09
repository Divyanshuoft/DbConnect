# scripts/redis_demo.py
import os
from dotenv import load_dotenv
import redis

load_dotenv(dotenv_path=".env")

REDIS_URL = os.environ["REDIS_URL"]  # should start with rediss://:PASSWORD@host:port

# Use an explicit pool; rediss:// implies TLS (no need to pass ssl=True)
pool = redis.ConnectionPool.from_url(
    REDIS_URL,
    max_connections=20,         # avoid empty-pool IndexError
    socket_timeout=5,
    socket_connect_timeout=5,
    retry_on_timeout=True,
)
r = redis.Redis(connection_pool=pool, decode_responses=True)

def cache_user(uid, name, ttl=60):
    r.set(f"user:{uid}", name, ex=int(ttl))
    return {"ok": True, "key": f"user:{uid}", "ttl": ttl}

def get_user(uid):
    val = r.get(f"user:{uid}")
    return {"key": f"user:{uid}", "value": val}

def ping():
    return {"pong": r.ping()}
