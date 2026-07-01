from pydantic import BaseModel


class Memory(BaseModel):
    conversation: str
    learned_preferences: str
    previous_reccomendation: str
    long_term_goals: str
    risk_profile: str
