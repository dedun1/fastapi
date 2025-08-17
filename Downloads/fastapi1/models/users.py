from pydantic import BaseModel, Field
from datetime import datetime

# -------- Request model (client -> API) --------
class UserIn(BaseModel):
    name: str
    age: str
    email: str

# -------- Response model (API -> client) --------
class UserOut(BaseModel):
    id: str
    name: str
    age: str
    email: str

# -------- Insertion model (stored in DB) --------
class UserDB(BaseModel):
    id: str
    name: str
    age: str
    email: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
