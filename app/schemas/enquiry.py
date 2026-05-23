from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Literal


class EnquiryCreate(BaseModel):
    customer_name: str
    channel: Literal["whatsapp", "email", "call"]
    message: str

    class Config:
        json_schema_extra = {
            "example": {
                "customer_name": "Sarah M.",
                "channel": "whatsapp",
                "message": "I need pricing information"
            }
        }


class EnquiryResponse(BaseModel):
    id: str
    customer_name: str
    channel: str
    message: str
    status: str

    sop_matched: Optional[str] = None
    suggested_response: Optional[str] = None
    escalation_reason: Optional[str] = None

    created_at: datetime

    class Config:
        from_attributes = True