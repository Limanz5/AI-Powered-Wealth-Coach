from datetime import date, datetime

from db.mongodb import get_db

db = get_db()


async def get_user(user_id: str):
    return await db["users"].find_one({"_id": user_id})


async def create_user(user: dict):
    result = await db["users"].insert_one(user)
    return {"id": str(result.inserted_id)}


async def get_goal(goal_id: str):
    return await db["Goals"].find_one({"_id": goal_id})


def convert_dates(obj):
    if isinstance(obj, dict):
        return {k: convert_dates(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [convert_dates(i) for i in obj]
    if isinstance(obj, date) and not isinstance(obj, datetime):
        return datetime(obj.year, obj.month, obj.day)
    return obj


async def create_goal(goal: dict):
    result = await db["Goals"].insert_one(convert_dates(goal))
    return {"id": str(result.inserted_id)}


async def get_transaction(transaction_id: str):
    return await db["transactions"].find_one({"_id": transaction_id})


async def create_transaction(transaction: dict):
    result = await db["transactions"].insert_one(transaction)
    return {"id": str(result.inserted_id)}


async def memory(memory_id: str):
    return await db["agent_memory"].find_one({"_id": memory_id})


async def create_memory(memory: dict):
    result = await db["agent_memory"].insert_one(memory)
    return {"id": str(result.inserted_id)}
