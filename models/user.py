from pydantic import BaseModel


class User(BaseModel):
    name: str
    email: str
    age: int
    occupation: str
    monthly_income: float
    monthly_expenses: float
    current_saving: float
    current_debt: float
    risk_tolerance: str
    currency: str
