from pydantic import BaseModel, Field, EmailStr
from datetime import datetime
from typing import Optional

# 1) What we need to INSERT a new user (everything required)
class UserInsertion(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    age: int = Field(..., ge=0, le=150)
    email: EmailStr

# 2) What a client can send to UPDATE a user (all optional → partial update)
class UserRequest(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    age: Optional[int] = Field(None, ge=0, le=150)
    email: Optional[EmailStr] = None

# 3) What we RETURN to the client
class UserResponse(BaseModel):
    id: int
    name: str
    age: int
    email: EmailStr
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True  # allows model_validate(ORM object)
