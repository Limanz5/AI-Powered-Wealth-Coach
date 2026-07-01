from fastapi import APIRouter
from services.ai_service import generate_financial_coaching
from services.alert_service import build_financial_context
from services.planning_service import wealth_plan
from services.scoring_service import financial_analysis, financial_score

router = APIRouter()


@router.get("/analysis/{user_id}")
async def get_analysis(user_id: str):
    return await financial_analysis(user_id)


@router.get("/generator/{user_id}")
async def generate_wealth(user_id: str):
    return await wealth_plan(user_id)


@router.get("/bridge/{user_id")
async def get_build_financial_context(user_id: str):
    return await build_financial_context(user_id)


@router.get("/agent/{user_message}")
async def agent(user_message: str, user_id: str):
    summary = await build_financial_context(user_id)

    reply = generate_financial_coaching(financial_summary=summary, user_message="")
    return reply
