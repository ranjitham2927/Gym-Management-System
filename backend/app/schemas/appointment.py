from pydantic import BaseModel, Field
from typing import Optional, Literal


class AppointmentBase(BaseModel):
    member_id: Optional[str] = None
    staff_id: Optional[str] = None
    date: str = Field(..., pattern=r"^\d{4}-\d{2}-\d{2}$")
    time: str = Field(..., pattern=r"^\d{2}:\d{2}$")
    status: Optional[Literal["Scheduled", "Completed", "Cancelled"]] = "Scheduled"


class AppointmentCreate(AppointmentBase):
    pass


class AppointmentUpdate(BaseModel):
    member_id: Optional[str] = None
    staff_id: Optional[str] = None
    date: Optional[str] = Field(None, pattern=r"^\d{4}-\d{2}-\d{2}$")
    time: Optional[str] = Field(None, pattern=r"^\d{2}:\d{2}$")
    status: Optional[Literal["Scheduled", "Completed", "Cancelled"]] = None


class AppointmentResponse(AppointmentBase):
    id: str

    class Config:
        from_attributes = True
