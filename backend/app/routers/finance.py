from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..models.finance import Finance
from ..schemas.finance import FinanceCreate, FinanceUpdate, FinanceResponse

router = APIRouter(prefix="/finance", tags=["Finance"])


@router.get("/", response_model=List[FinanceResponse])
def get_finance_entries(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    entries = db.query(Finance).offset(skip).limit(limit).all()
    return entries


@router.get("/{finance_id}", response_model=FinanceResponse)
def get_finance_entry(finance_id: str, db: Session = Depends(get_db)):
    entry = db.query(Finance).filter(Finance.id == finance_id).first()
    if not entry:
        raise HTTPException(status_code=404, detail="Finance entry not found")
    return entry


@router.post("/", response_model=FinanceResponse)
def create_finance_entry(entry: FinanceCreate, db: Session = Depends(get_db)):
    db_entry = Finance(**entry.model_dump())
    db.add(db_entry)
    db.commit()
    db.refresh(db_entry)
    return db_entry


@router.put("/{finance_id}", response_model=FinanceResponse)
def update_finance_entry(finance_id: str, entry: FinanceUpdate, db: Session = Depends(get_db)):
    db_entry = db.query(Finance).filter(Finance.id == finance_id).first()
    if not db_entry:
        raise HTTPException(status_code=404, detail="Finance entry not found")
    
    update_data = entry.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_entry, field, value)
    
    db.commit()
    db.refresh(db_entry)
    return db_entry


@router.delete("/{finance_id}")
def delete_finance_entry(finance_id: str, db: Session = Depends(get_db)):
    db_entry = db.query(Finance).filter(Finance.id == finance_id).first()
    if not db_entry:
        raise HTTPException(status_code=404, detail="Finance entry not found")
    
    db.delete(db_entry)
    db.commit()
    return {"message": "Finance entry deleted successfully"}
