# "_id": {"$oid": "6a228210413f7b3160f0a5db"},
from datetime import datetime

from bson import ObjectId
from db.mongodb import db
from fastapi import HTTPException
from services.planning_service import fetch_goals, fetch_user
from services.scoring_service import (
    fetch_transactions,
    financial_analysis,
    financial_score,
)


async def build_financial_context(user_id: str):
    user = await fetch_user(user_id)
    transactions = await fetch_transactions(user_id)
    income = user["monthly_income"]

    total_expenses = sum(t["amount"] for t in transactions)
    savings = income - total_expenses
    savings_rate = savings / income * 100 if income > 0 else 0
    current_savings = user["current_saving"]
    goals = await fetch_goals(user_id)
    goal_analyses = []

    for goal in goals:
        months_remaining = 0

        target_amount = goal["target_amount"]
        deadline = goal["deadline"]

        if isinstance(deadline, str):
            deadline = datetime.strptime(deadline, "%Y-%m-%d")
        today = datetime.today()

        months_remaining = (deadline.year - today.year) * 12 + (
            deadline.month - today.month
        )
        remaining_amount = target_amount - current_savings
        if months_remaining > 0:
            monthly_saving_needed = remaining_amount / months_remaining
        else:
            monthly_saving_needed = None

        goal_analyses.append(
            {
                "name": goal["goal_name"],
                "target amount": target_amount,
                "remaining_amount": remaining_amount,
                "months_remaining": months_remaining,
                "monthly_saving_needed": monthly_saving_needed,
            }
        )
    analysis = await financial_analysis(user_id)

    score = financial_score(analysis)

    return {
        "income": income,
        "expenses": total_expenses,
        # "savings": savings,
        "savings_rate": savings_rate,
        # "current_savings": current_savings,
        "goal analysis": goal_analyses,
        # "analysis": analysis,
        "financial_score": score,
    }
