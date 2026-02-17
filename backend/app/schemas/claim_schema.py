from pydantic import BaseModel
from datetime import datetime

class ClaimResponse(BaseModel):
    id: int
    damage_percent: float
    estimated_cost: float
    fraud_score: float
    created_at: datetime

    class Config:
        from_attributes = True
