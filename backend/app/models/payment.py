from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, Enum
from sqlalchemy.dialects.mysql import CHAR
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import uuid
from ..database import Base


class Payment(Base):
    __tablename__ = "payments"

    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    member_id = Column(CHAR(36), ForeignKey("members.id"), nullable=True)
    package = Column(String(255), nullable=True)
    amount = Column(Integer, nullable=False)
    payment_date = Column(String(10), nullable=False)
    payment_status = Column(Enum("Paid", "Pending", "Cancelled"), default="Pending")
    created_at = Column(DateTime, server_default=func.now())

    member = relationship("Member", backref="payments")
