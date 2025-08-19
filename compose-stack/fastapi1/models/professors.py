from pydantic import BaseModel, Field
from datetime import datetime

class ProfessorIn(BaseModel):
    name: str
    age: str
    email: str

class ProfessorOut(BaseModel):
    id: str
    name: str
    age: str
    email: str

class ProfessorDB(BaseModel):
    id: str
    name: str
    age: str
    email: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
