from sqlalchemy import Column, String, Integer, Text, Enum
from sqlalchemy.dialects.mysql import CHAR
import uuid
from ..database import Base


class Finance(Base):
    __tablename__ = "finance"

    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    type = Column(Enum("Income", "Expense"), nullable=False)
    category = Column(String(100), nullable=True)
    amount = Column(Integer, nullable=False)
    description = Column(Text, nullable=True)
    date = Column(String(10), nullable=False)
