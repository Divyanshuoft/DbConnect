import os
from dotenv import load_dotenv
load_dotenv()
PG_DSN = os.getenv("PG_DSN")
MONGO_URI = os.getenv("MONGO_URI")
REDIS_URL = os.getenv("REDIS_URL")