from pydantic import BaseModel, Field, EmailStr
from typing import Optional, Literal


class EnquiryBase(BaseModel):
    client_name: str = Field(..., min_length=1, max_length=255)
    email: Optional[EmailStr] = None
    contact_number: Optional[str] = Field(None, max_length=20)
    address: Optional[str] = None
    enquiry_type: Optional[str] = Field(None, max_length=100)
    source: Optional[str] = Field(None, max_length=100)
    enquiry_date: str = Field(..., pattern=r"^\d{4}-\d{2}-\d{2}$")
    response: Optional[str] = None
    status: Optional[Literal["Open", "Resolved", "Closed"]] = "Open"


class EnquiryCreate(EnquiryBase):
    pass


class EnquiryUpdate(BaseModel):
    client_name: Optional[str] = Field(None, min_length=1, max_length=255)
    email: Optional[EmailStr] = None
    contact_number: Optional[str] = Field(None, max_length=20)
    address: Optional[str] = None
    enquiry_type: Optional[str] = Field(None, max_length=100)
    source: Optional[str] = Field(None, max_length=100)
    enquiry_date: Optional[str] = Field(None, pattern=r"^\d{4}-\d{2}-\d{2}$")
    response: Optional[str] = None
    status: Optional[Literal["Open", "Resolved", "Closed"]] = None


class EnquiryResponse(EnquiryBase):
    id: str

    class Config:
        from_attributes = True
