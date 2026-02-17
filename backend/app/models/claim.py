from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime
from app.core.database import Base

class Claim(Base):
    __tablename__ = "claims"

    id = Column(Integer, primary_key=True, index=True)
    damage_type = Column(String)
    damage_percent = Column(Float)
    estimated_cost = Column(Float)
    fraud_score = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)
