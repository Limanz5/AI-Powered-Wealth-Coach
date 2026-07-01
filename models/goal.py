from datetime import date

from pydantic import BaseModel


class Goal(BaseModel):
    user_id: str
    goal_name: str
    target_amount: float
    deadline: date
    priority: int
