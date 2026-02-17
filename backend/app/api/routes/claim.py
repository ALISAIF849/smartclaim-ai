from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session
import shutil
import os

from app.core.deps import get_db
from app.services.claim_service import process_claim
from app.schemas.claim_schema import ClaimResponse

router = APIRouter(prefix="/claim", tags=["Claim"])

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/", response_model=ClaimResponse)
async def create_claim(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    claim = process_claim(db, file_path)
    return claim
