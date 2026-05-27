from pydantic import BaseModel, Field
from typing import Optional, Literal


class StaffBase(BaseModel):
    staff_name: str = Field(..., min_length=1, max_length=255)
    role: str = Field(..., min_length=1, max_length=100)
    phone: Optional[str] = Field(None, max_length=20)
    gender: Optional[Literal["Male", "Female", "Other"]] = None
    address: Optional[str] = None
    joining_date: Optional[str] = Field(None, pattern=r"^\d{4}-\d{2}-\d{2}$")
    status: Optional[Literal["Active", "Inactive"]] = "Active"


class StaffCreate(StaffBase):
    employee_id: Optional[str] = Field(None, max_length=50)


class StaffUpdate(BaseModel):
    employee_id: Optional[str] = Field(None, max_length=50)
    staff_name: Optional[str] = Field(None, min_length=1, max_length=255)
    role: Optional[str] = Field(None, min_length=1, max_length=100)
    phone: Optional[str] = Field(None, max_length=20)
    gender: Optional[Literal["Male", "Female", "Other"]] = None
    address: Optional[str] = None
    joining_date: Optional[str] = Field(None, pattern=r"^\d{4}-\d{2}-\d{2}$")
    status: Optional[Literal["Active", "Inactive"]] = None


class StaffResponse(StaffBase):
    id: str
    employee_id: Optional[str] = None

    class Config:
        from_attributes = True
