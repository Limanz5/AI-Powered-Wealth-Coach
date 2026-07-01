from db.crud import create_goal, get_goal
from fastapi import APIRouter
from models.goal import Goal

router = APIRouter()


@router.get("/goals/{id}")
async def read_goal(id: str):
    return await get_goal(id)


@router.post("/goals/")
async def add_goal(goal: Goal):
    return await create_goal(goal.model_dump())
