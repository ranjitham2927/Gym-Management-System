from sqlalchemy import Column, String, DateTime, ForeignKey, Enum
from sqlalchemy.dialects.mysql import CHAR
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import uuid
from ..database import Base


class Lead(Base):
    __tablename__ = "leads"

    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String(255), nullable=False)
    email = Column(String(255), nullable=True)
    phone = Column(String(20), nullable=True)
    gender = Column(Enum("Male", "Female", "Other"), nullable=True)
    lead_through = Column(String(100), nullable=True)
    assigned_staff = Column(CHAR(36), ForeignKey("staff.id"), nullable=True)
    follow_up_date = Column(String(10), nullable=True)
    status = Column(Enum("New", "Contacted", "Converted", "Lost"), default="New")
    created_at = Column(DateTime, server_default=func.now())

    staff = relationship("Staff", backref="leads")
