from fastapi import FastAPI

from app.database import engine, Base
from app.routes.enquiry import router as enquiry_router
from app.models.followup import FollowUp
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Closira Backend API",
    description="""
    REST API backend for Closira's customer enquiry workflow system.

    Features:
    - Enquiry creation
    - Async SOP processing
    - Escalation workflows
    - Follow-up scheduling
    - Conversation history tracking
    """,
    version="1.0.0"
)

app.include_router(enquiry_router)


@app.get("/")
def root():
    return {"message": "Closira Backend Running"}


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }