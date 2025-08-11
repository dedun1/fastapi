from pydantic import BaseModel, Field, EmailStr
from datetime import datetime

class ProfessorIn(BaseModel):
    name: str
    age: int
    email: EmailStr

class ProfessorDB(BaseModel):
    name: str
    age: int
    email: EmailStr
    created_at: datetime | None = None

class ProfessorOut(BaseModel):
    id: int
    name: str
    age: int
    email: EmailStr
    created_at: datetime | None = None

    class Config:
        from_attributes = True
