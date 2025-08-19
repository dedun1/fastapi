# fastapi1/databases/db.py

import os
from motor.motor_asyncio import AsyncIOMotorClient
from qdrant_client import QdrantClient

# --- Read settings from environment (provided by .env via docker-compose) ---
MONGO_URL   = os.getenv("MONGO_URL",   "mongodb://root:example@mongo:27017")
MONGO_DB    = os.getenv("MONGO_DB_NAME", "userdb")
QDRANT_URL  = os.getenv("QDRANT_URL",  "http://qdrant:6333")

# --- MongoDB (Motor) singleton clients ---
_mongo_client: AsyncIOMotorClient = AsyncIOMotorClient(MONGO_URL)
db = _mongo_client[MONGO_DB]

# Define your collections here
user_collection      = db["users"]
professor_collection = db["professors"]

# --- Qdrant client singleton ---
qdrant = QdrantClient(url=QDRANT_URL)

# (Optional) small helper for FastAPI dependencies
async def get_db():
    """Yield the Mongo database handle for request-scoped dependencies."""
    yield db