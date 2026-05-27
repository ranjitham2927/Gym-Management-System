from pydantic import BaseModel, Field
from typing import Optional, Literal


class FinanceBase(BaseModel):
    type: Literal["Income", "Expense"]
    category: Optional[str] = Field(None, max_length=100)
    amount: int = Field(..., ge=0)
    description: Optional[str] = None
    date: str = Field(..., pattern=r"^\d{4}-\d{2}-\d{2}$")


class FinanceCreate(FinanceBase):
    pass


class FinanceUpdate(BaseModel):
    type: Optional[Literal["Income", "Expense"]] = None
    category: Optional[str] = Field(None, max_length=100)
    amount: Optional[int] = Field(None, ge=0)
    description: Optional[str] = None
    date: Optional[str] = Field(None, pattern=r"^\d{4}-\d{2}-\d{2}$")


class FinanceResponse(FinanceBase):
    id: str

    class Config:
        from_attributes = True
