from sqlalchemy.orm import Session
from app.models.claim import Claim
from ai_engine.yolo_model import detect_damage
from ai_engine.cost_estimator import estimate_cost
from ai_engine.fraud_detection import generate_hash, fraud_score

def process_claim(db: Session, file_path: str):
    result = detect_damage(file_path)

    # Extract real YOLO boxes count
    damage_boxes = len(result.boxes)
    damage_percent = min(damage_boxes * 10, 100)

    cost = estimate_cost(damage_percent)

    hash_val = generate_hash(file_path)
    fraud = fraud_score(hash_val)

    new_claim = Claim(
        damage_type="detected",
        damage_percent=damage_percent,
        estimated_cost=cost,
        fraud_score=fraud
    )

    db.add(new_claim)
    db.commit()
    db.refresh(new_claim)

    return new_claim
