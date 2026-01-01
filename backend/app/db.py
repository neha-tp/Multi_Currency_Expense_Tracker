from motor.motor_asyncio import AsyncIOMotorClient
from config import MONGODB_URI, MONGODB_DB

# 1) Create a single MongoDB client for the whole app (reused connection pool)
mongo_client=AsyncIOMotorClient(MONGODB_URI)

# 2) Pick the database inside MongoDB
db=mongo_client[MONGODB_DB]

# 3) Collections (similar to "tables" in SQL)
expenses_col=db["expenses"]

# 4) Dependency-like getter (optional, similar idea to get_db)
def get_db():
    return db
