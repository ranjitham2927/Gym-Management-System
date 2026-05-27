from sqlalchemy import Column, String, Enum, Text
from sqlalchemy.dialects.mysql import CHAR
import uuid
from ..database import Base


class Staff(Base):
    __tablename__ = "staff"

    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    employee_id = Column(String(50), nullable=True)
    staff_name = Column(String(255), nullable=False)
    role = Column(String(100), nullable=False)
    phone = Column(String(20), nullable=True)
    gender = Column(Enum("Male", "Female", "Other"), nullable=True)
    address = Column(Text, nullable=True)
    joining_date = Column(String(10), nullable=True)
    status = Column(Enum("Active", "Inactive"), default="Active")
