from sqlalchemy import Column, String, Text, Enum
from sqlalchemy.dialects.mysql import CHAR
import uuid
from ..database import Base


class Enquiry(Base):
    __tablename__ = "enquiries"

    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    client_name = Column(String(255), nullable=False)
    email = Column(String(255), nullable=True)
    contact_number = Column(String(20), nullable=True)
    address = Column(Text, nullable=True)
    enquiry_type = Column(String(100), nullable=True)
    source = Column(String(100), nullable=True)
    enquiry_date = Column(String(10), nullable=False)
    response = Column(Text, nullable=True)
    status = Column(Enum("Open", "Resolved", "Closed"), default="Open")
