from pydantic import BaseModel, Field
from typing import Optional, List


class PackageBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    price: int = Field(..., ge=0)
    duration: int = Field(..., ge=1)
    services: Optional[List[str]] = None


class PackageCreate(PackageBase):
    pass


class PackageUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = None
    price: Optional[int] = Field(None, ge=0)
    duration: Optional[int] = Field(None, ge=1)
    services: Optional[List[str]] = None


class PackageResponse(PackageBase):
    id: str

    class Config:
        from_attributes = True
