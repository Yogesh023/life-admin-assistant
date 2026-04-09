from motor.motor_asyncio import AsyncIOMotorClient
from app.config.settings import get_settings

settings = get_settings()
client = AsyncIOMotorClient(settings.MONGODB_URL)
db = client[settings.DB_NAME]
documents_collection = db["documents"]
