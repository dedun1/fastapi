from pydantic import BaseModel, Field, EmailStr
from datetime import datetime
from typing import Optional

class ProfessorInsertion(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    age: int = Field(..., ge=0, le=150)
    email: EmailStr

class ProfessorRequest(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    age: Optional[int] = Field(None, ge=0, le=150)
    email: Optional[EmailStr] = None

class ProfessorResponse(BaseModel):
    id: int
    name: str
    age: int
    email: EmailStr
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True
