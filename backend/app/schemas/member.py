from pydantic import BaseModel, Field, EmailStr
from typing import Optional, Literal
from datetime import datetime


class MemberBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    email: Optional[EmailStr] = None
    phone: Optional[str] = Field(None, max_length=20)
    gender: Optional[Literal["Male", "Female", "Other"]] = None
    membership_type: str = Field(..., min_length=1, max_length=100)
    start_date: str = Field(..., pattern=r"^\d{4}-\d{2}-\d{2}$")
    end_date: str = Field(..., pattern=r"^\d{4}-\d{2}-\d{2}$")
    status: Optional[Literal["Active", "Expired", "Pending"]] = "Active"


class MemberCreate(MemberBase):
    member_id: str = Field(..., min_length=1, max_length=50)


class MemberUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    email: Optional[EmailStr] = None
    phone: Optional[str] = Field(None, max_length=20)
    gender: Optional[Literal["Male", "Female", "Other"]] = None
    membership_type: Optional[str] = Field(None, min_length=1, max_length=100)
    start_date: Optional[str] = Field(None, pattern=r"^\d{4}-\d{2}-\d{2}$")
    end_date: Optional[str] = Field(None, pattern=r"^\d{4}-\d{2}-\d{2}$")
    status: Optional[Literal["Active", "Expired", "Pending"]] = None


class MemberResponse(MemberBase):
    id: str
    member_id: str
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True
