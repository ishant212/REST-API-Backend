from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from pydantic import Field


class FollowUpCreate(BaseModel):
    delay_minutes: int = Field(gt=0)
    message_template: Optional[str] = None

    class Config:
        json_schema_extra = {
            "example": {
                "delay_minutes": 30,
                "message_template": "Following up regarding your enquiry."
            }
        }


class FollowUpResponse(BaseModel):
    id: str
    enquiry_id: str
    message_template: Optional[str]
    scheduled_for: datetime
    status: str

    class Config:
        from_attributes = True