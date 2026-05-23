from fastapi import APIRouter, Depends, BackgroundTasks, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.enquiry import Enquiry
from app.schemas.enquiry import EnquiryCreate, EnquiryResponse
from app.workers.background_tasks import process_enquiry

from app.schemas.escalation import EscalationRequest
from app.utils.logger import logger

from datetime import datetime, timedelta

from app.models.followup import FollowUp
from app.schemas.followup import (
    FollowUpCreate,
    FollowUpResponse
)

router = APIRouter()


@router.post(
    "/enquiry",
    response_model=EnquiryResponse,
    summary="Create a new customer enquiry",
    description="Creates a new enquiry and triggers async SOP processing."
)
def create_enquiry(
    enquiry: EnquiryCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):

    new_enquiry = Enquiry(
        customer_name=enquiry.customer_name,
        channel=enquiry.channel,
        message=enquiry.message
    )

    db.add(new_enquiry)
    db.commit()
    db.refresh(new_enquiry)

    background_tasks.add_task(
        process_enquiry,
        new_enquiry.id
    )
    logger.info(
        f"Enquiry created: {new_enquiry.id}"
    )

    return new_enquiry

@router.get(
    "/enquiry/{enquiry_id}/history",
    response_model=EnquiryResponse,
    summary="Get enquiry history",
    description="Returns enquiry details, SOP match, escalation status, and conversation state."
)
def get_enquiry_history(
    enquiry_id: str,
    db: Session = Depends(get_db)
):

    enquiry = db.query(Enquiry).filter(
        Enquiry.id == enquiry_id
    ).first()

    if not enquiry:
        raise HTTPException(
            status_code=404,
            detail="Enquiry not found"
        )

    return enquiry



@router.post(
    "/enquiry/{enquiry_id}/follow-up",
    response_model=FollowUpResponse,
    summary="Schedule a follow-up",
    description="Schedules a follow-up task for an enquiry."
)
def schedule_followup(
    enquiry_id: str,
    followup_data: FollowUpCreate,
    db: Session = Depends(get_db)
):

    enquiry = db.query(Enquiry).filter(
        Enquiry.id == enquiry_id
    ).first()

    if not enquiry:
        raise HTTPException(
            status_code=404,
            detail="Enquiry not found"
        )

    scheduled_time = datetime.utcnow() + timedelta(
        minutes=followup_data.delay_minutes
    )

    followup = FollowUp(
        enquiry_id=enquiry_id,
        message_template=followup_data.message_template,
        scheduled_for=scheduled_time
    )

    db.add(followup)
    db.commit()
    db.refresh(followup)

    return followup


@router.post(
    "/enquiry/{enquiry_id}/escalate",
    summary="Escalate enquiry",
    description="Escalates an enquiry to a human support agent."
)
def escalate_enquiry(
    enquiry_id: str,
    escalation_data: EscalationRequest,
    db: Session = Depends(get_db)
):

    enquiry = db.query(Enquiry).filter(
        Enquiry.id == enquiry_id
    ).first()

    if not enquiry:
        raise HTTPException(
            status_code=404,
            detail="Enquiry not found"
        )

    enquiry.status = "escalated"
    enquiry.escalation_reason = escalation_data.reason

    db.commit()

    return {
        "message": "Enquiry escalated successfully",
        "enquiry_id": enquiry.id,
        "status": enquiry.status,
        "reason": enquiry.escalation_reason
    }