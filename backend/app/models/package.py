from sqlalchemy import Column, String, Integer, Text, JSON
from sqlalchemy.dialects.mysql import CHAR
import uuid
from ..database import Base


class Package(Base):
    __tablename__ = "packages"

    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    price = Column(Integer, nullable=False)
    duration = Column(Integer, nullable=False)  # in days
    services = Column(JSON, nullable=True)  # stored as JSON array
