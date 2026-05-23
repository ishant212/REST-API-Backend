from sqlalchemy import Column, String, Text, DateTime
from datetime import datetime
import uuid

from app.database import Base


class Enquiry(Base):
    __tablename__ = "enquiries"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    customer_name = Column(String, nullable=False)
    channel = Column(String, nullable=False)
    message = Column(Text, nullable=False)

    status = Column(String, default="new")

    sop_matched = Column(String, nullable=True)
    suggested_response = Column(Text, nullable=True)

    escalation_reason = Column(Text, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow)