from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..models.staff_attendance import StaffAttendance
from ..schemas.staff_attendance import StaffAttendanceCreate, StaffAttendanceUpdate, StaffAttendanceResponse

router = APIRouter(prefix="/staff-attendance", tags=["Staff Attendance"])


@router.get("/", response_model=List[StaffAttendanceResponse])
def get_attendance(
    skip: int = 0, 
    limit: int = 100, 
    date: str = None,
    staff_id: str = None,
    db: Session = Depends(get_db)
):
    query = db.query(StaffAttendance)
    if date:
        query = query.filter(StaffAttendance.date == date)
    if staff_id:
        query = query.filter(StaffAttendance.staff_id == staff_id)
    return query.offset(skip).limit(limit).all()


@router.get("/{attendance_id}", response_model=StaffAttendanceResponse)
def get_attendance_record(attendance_id: str, db: Session = Depends(get_db)):
    attendance = db.query(StaffAttendance).filter(StaffAttendance.id == attendance_id).first()
    if not attendance:
        raise HTTPException(status_code=404, detail="Attendance record not found")
    return attendance


@router.post("/", response_model=StaffAttendanceResponse)
def create_attendance(attendance: StaffAttendanceCreate, db: Session = Depends(get_db)):
    db_attendance = StaffAttendance(**attendance.model_dump())
    db.add(db_attendance)
    db.commit()
    db.refresh(db_attendance)
    return db_attendance


@router.put("/{attendance_id}", response_model=StaffAttendanceResponse)
def update_attendance(attendance_id: str, attendance: StaffAttendanceUpdate, db: Session = Depends(get_db)):
    db_attendance = db.query(StaffAttendance).filter(StaffAttendance.id == attendance_id).first()
    if not db_attendance:
        raise HTTPException(status_code=404, detail="Attendance record not found")
    
    update_data = attendance.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_attendance, field, value)
    
    db.commit()
    db.refresh(db_attendance)
    return db_attendance


@router.delete("/{attendance_id}")
def delete_attendance(attendance_id: str, db: Session = Depends(get_db)):
    db_attendance = db.query(StaffAttendance).filter(StaffAttendance.id == attendance_id).first()
    if not db_attendance:
        raise HTTPException(status_code=404, detail="Attendance record not found")
    
    db.delete(db_attendance)
    db.commit()
    return {"message": "Attendance record deleted successfully"}
