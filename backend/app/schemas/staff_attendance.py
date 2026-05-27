from pydantic import BaseModel, Field
from typing import Optional, Literal


class StaffAttendanceBase(BaseModel):
    staff_id: str
    date: str = Field(..., pattern=r"^\d{4}-\d{2}-\d{2}$")
    status: Optional[Literal["Present", "Absent", "Half Day"]] = "Present"
    check_in: Optional[str] = None
    check_out: Optional[str] = None


class StaffAttendanceCreate(StaffAttendanceBase):
    pass


class StaffAttendanceUpdate(BaseModel):
    status: Optional[Literal["Present", "Absent", "Half Day"]] = None
    check_in: Optional[str] = None
    check_out: Optional[str] = None


class StaffAttendanceResponse(StaffAttendanceBase):
    id: str

    class Config:
        from_attributes = True
