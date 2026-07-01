from db.crud import create_user, get_user
from fastapi import APIRouter
from models.user import User

router = APIRouter()


@router.get("/users/{id}")
async def read_user(id: str):
    return await get_user(id)


@router.post("/users/")
async def add_user(user: User):
    return await create_user(user.model_dump())
