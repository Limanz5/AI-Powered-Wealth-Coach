from db.crud import create_transaction, get_transaction
from fastapi import APIRouter
from models.transaction import Transaction

router = APIRouter()


@router.get("/transaction/{id}")
async def read_transaction(id: str):
    return await get_transaction(id)


@router.post("/transactions/")
async def add_transaction(transaction: Transaction):
    return await create_transaction(transaction.model_dump())
