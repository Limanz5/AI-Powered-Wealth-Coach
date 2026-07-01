# wealth plans
# get goal target, current saving, deadline,
# calculates remaining amount, months left
# and finally remaining amount /months
from datetime import datetime

from bson import ObjectId
from db.mongodb import db
from fastapi import HTTPException


async def fetch_user(user_id: str):
    user = await db["users"].find_one({"_id": ObjectId(user_id)})

    if user is None:
        raise HTTPException(status_code=404, detail="user not known")
    return user


async def fetch_goals(user_id: str):
    goals = await db["Goals"].find({"user_id": user_id}).to_list(length=None)

    return goals


async def wealth_plan(user_id: str):
    user = await fetch_user(user_id)
    goals = await fetch_goals(user_id)

    months_remaining = 0
    target_amount = goals["target_amount"]
    current_savings = user["current_savings"]
    deadline = datetime.strptime(goals["deadline"], "%y-%m-%d")
    today = datetime.today()

    months_remaining = (deadline.year - today.year) * 12 + (
        deadline.month - today.month
    )
    remaining_amount = target_amount - current_savings
    monthly_saving_needed = remaining_amount / months_remaining
    return {
        "target_amount": target_amount,
        "current_savings": current_savings,
        "remaining_amount": remaining_amount,
        "months_remaining": months_remaining,
        "monthly_saving_needed": monthly_saving_needed,
    }
