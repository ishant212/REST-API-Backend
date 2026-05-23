from pydantic import BaseModel


class EscalationRequest(BaseModel):
    reason: str

    class Config:
        json_schema_extra = {
            "example": {
                "reason": "Customer requested manager support"
            }
        }