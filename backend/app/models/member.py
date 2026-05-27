from sqlalchemy import Column, String, DateTime, Enum
from sqlalchemy.dialects.mysql import CHAR
from sqlalchemy.sql import func
import uuid
from ..database import Base


class Member(Base):
    __tablename__ = "members"

    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    member_id = Column(String(50), unique=True, nullable=False)
    name = Column(String(255), nullable=False)
    email = Column(String(255), nullable=True)
    phone = Column(String(20), nullable=True)
    gender = Column(Enum("Male", "Female", "Other"), nullable=True)
    membership_type = Column(String(100), nullable=False)
    start_date = Column(String(10), nullable=False)
    end_date = Column(String(10), nullable=False)
    status = Column(Enum("Active", "Expired", "Pending"), default="Active")
    created_at = Column(DateTime, server_default=func.now())
