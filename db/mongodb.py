import os

from motor.motor_asyncio import AsyncIOMotorClient

MONGO_URL = os.getenv(
    "MONGO_URL",
    "mongodb+srv://l6601277_db_user:JcGxXR1x3vpfST5R@cluster0.kecredf.mongodb.net/",
)
db_name = "wealth_management"
client = AsyncIOMotorClient(MONGO_URL, tls=True, tlsAllowInvalidCertificates=True)
db = client[db_name]


def get_db():
    return db
