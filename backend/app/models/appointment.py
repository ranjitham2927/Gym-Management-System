from sqlalchemy import Column, String, ForeignKey, Enum
from sqlalchemy.dialects.mysql import CHAR
from sqlalchemy.orm import relationship
import uuid
from ..database import Base


class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    member_id = Column(CHAR(36), ForeignKey("members.id"), nullable=True)
    staff_id = Column(CHAR(36), ForeignKey("staff.id"), nullable=True)
    date = Column(String(10), nullable=False)
    time = Column(String(10), nullable=False)
    status = Column(Enum("Scheduled", "Completed", "Cancelled"), default="Scheduled")

    member = relationship("Member", backref="appointments")
    staff = relationship("Staff", backref="appointments")
