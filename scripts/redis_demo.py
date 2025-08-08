import redis
r = redis.Redis(host="localhost", port=6379, decode_responses=True)

def cache_user(uid, name):
    r.set(f"user:{uid}", name, ex=60)
    return {"ok": True, "ttl": 60}

def get_user(uid):
    val = r.get(f"user:{uid}")
    return {"key": f"user:{uid}", "value": val}
