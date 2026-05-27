from sqlalchemy import Column, String, ForeignKey, Enum
from sqlalchemy.dialects.mysql import CHAR
from sqlalchemy.orm import relationship
import uuid
from ..database import Base


class StaffAttendance(Base):
    __tablename__ = "staff_attendance"

    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    staff_id = Column(CHAR(36), ForeignKey("staff.id"), nullable=False)
    date = Column(String(10), nullable=False)
    status = Column(Enum("Present", "Absent", "Half Day"), default="Present")
    check_in = Column(String(10), nullable=True)
    check_out = Column(String(10), nullable=True)

    staff = relationship("Staff", backref="attendance_records")
