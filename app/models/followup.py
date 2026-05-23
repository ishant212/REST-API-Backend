from sqlalchemy import Column, String, Text, DateTime, ForeignKey
from datetime import datetime, timedelta
import uuid

from app.database import Base


class FollowUp(Base):

    __tablename__ = "followups"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))

    enquiry_id = Column(
        String,
        ForeignKey("enquiries.id"),
        nullable=False
    )

    message_template = Column(Text, nullable=True)

    scheduled_for = Column(DateTime, nullable=False)

    status = Column(String, default="pending")

    created_at = Column(DateTime, default=datetime.utcnow)