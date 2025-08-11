from pydantic import BaseModel, Field, EmailStr
from datetime import datetime

# -------- Request model (client -> API) --------
class UserIn(BaseModel):
    name: str
    age: int
    email: EmailStr

# -------- Insertion model (server -> DB) --------
# Mirrors what we persist. In Postgres `id` is auto-made, so it's not here.
class UserDB(BaseModel):
    name: str
    age: int
    email: EmailStr
    created_at: datetime | None = None  # DB will set this; we fill it from ORM after insert if needed.

# -------- Response model (API -> client) --------
class UserOut(BaseModel):
    id: int
    name: str
    age: int
    email: EmailStr
    created_at: datetime | None = None

    class Config:
        from_attributes = True  # allows model_validate(ORM object)
