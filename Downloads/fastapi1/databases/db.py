from pydantic_settings import BaseSettings
from motor.motor_asyncio import AsyncIOMotorClient

# Singleton config class
class AppConfig(BaseSettings):
    mongo_url: str = "mongodb://localhost:27017"
    mongo_db_name: str = "userdb"

# Create one config instance (singleton)
config = AppConfig()

# Create one MongoDB client (singleton)
_client = AsyncIOMotorClient(config.mongo_url)
db = _client[config.mongo_db_name]

# Collections
user_collection = db["users"]
professor_collection = db["professors"]
