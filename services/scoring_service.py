# financial analysis
# fetch user transactions,fetch user income and calculate total spending, savings, saving rate ,largest spending category.
#

from bson import ObjectId
from db.mongodb import db
from fastapi import HTTPException


async def fetch_user(user_id: str):
    user = await db["users"].find_one({"_id": ObjectId(user_id)})

    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    return user


async def fetch_transactions(user_id: str):
    transaction = (
        await db["transactions"].find({"user_id": user_id}).to_list(length=None)
    )
    return transaction


async def fetch_income(user_id: str):
    return ".."


async def financial_analysis(user_id: str):

    user = await fetch_user(user_id)

    transactions = await fetch_transactions(user_id)

    income = user["monthly_income"]

    total_expenses = sum(t["amount"] for t in transactions)

    savings = income - total_expenses

    savings_rate = savings / income * 100 if income > 0 else 0

    # largest_saving_category , average_daily_spending, cash_remaining_this_month, progress_towards_goals, number_of_trnsactions,
    # months_over_months_spending_change, number_of_transactions

    return {
        "income": income,
        "expenses": total_expenses,
        "savings": savings,
        "savings_rate": savings_rate,
    }


def financial_score(analysis: dict):

    score = 0

    if analysis["savings_rate"] >= 20:
        score += 40

    elif analysis["savings_rate"] >= 10:
        score += 20

    if analysis["expenses"] < analysis["income"]:
        score += 30

    return min(score, 100)
