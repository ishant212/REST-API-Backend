from app.database import SessionLocal
from app.models.enquiry import Enquiry
from app.services.sop_matcher import match_sop
from app.utils.logger import logger

from app.constants.status import (
    PROCESSED,
    ESCALATED
)


def process_enquiry(enquiry_id: str):

    db = SessionLocal()

    try:

        enquiry = db.query(Enquiry).filter(
            Enquiry.id == enquiry_id
        ).first()

        if not enquiry:
            return

        result = match_sop(enquiry.message)

        if result:

            enquiry.sop_matched = result["matched_sop"]
            enquiry.suggested_response = result["response"]
            enquiry.status = PROCESSED
            logger.info(
                f"SOP matched for enquiry {enquiry.id}: {result['matched_sop']}"
            )

        else:

            enquiry.status = ESCALATED
            enquiry.escalation_reason = "No matching SOP found"
            logger.warning(
                f"Escalation triggered for enquiry {enquiry.id}"
            )

        db.commit()

    finally:
        db.close()