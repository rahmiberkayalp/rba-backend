from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(
    title="RBA Backend",
    description="API for macro data ingestion, index computation, and RBA services.",
    version="0.1.0",
)

@app.get("/")
def root():
    return {"service": "rba-backend", "status": "running"}

app.include_router(router, prefix="/api")
