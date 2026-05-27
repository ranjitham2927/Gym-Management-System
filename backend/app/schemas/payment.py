from pydantic import BaseModel, Field
from typing import Optional, Literal
from datetime import datetime


class PaymentBase(BaseModel):
    member_id: Optional[str] = None
    package: Optional[str] = Field(None, max_length=255)
    amount: int = Field(..., ge=0)
    payment_date: str = Field(..., pattern=r"^\d{4}-\d{2}-\d{2}$")
    payment_status: Optional[Literal["Paid", "Pending", "Cancelled"]] = "Pending"


class PaymentCreate(PaymentBase):
    pass


class PaymentUpdate(BaseModel):
    member_id: Optional[str] = None
    package: Optional[str] = Field(None, max_length=255)
    amount: Optional[int] = Field(None, ge=0)
    payment_date: Optional[str] = Field(None, pattern=r"^\d{4}-\d{2}-\d{2}$")
    payment_status: Optional[Literal["Paid", "Pending", "Cancelled"]] = None


class PaymentResponse(PaymentBase):
    id: str
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True
