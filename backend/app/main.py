from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import claim
from app.core.init_db import init_db

app = FastAPI(
    title="SmartClaim AI",
    version="1.0.0",
    description="Real-Time AI Insurance Damage Assessment API"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(claim.router)

@app.get("/")
def root():
    return {"message": "SmartClaim AI Backend Running"}

@app.on_event("startup")
def startup():
    init_db()
