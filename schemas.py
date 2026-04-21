from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# --- USER SCHEMAS ---
class UserRegister(BaseModel):
    username: str
    password: str
    role: str

class UserLogin(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str
    role: str

# --- EVENT SCHEMAS ---
class EventCreate(BaseModel):
    title: str
    start: datetime
    end: datetime
    description: Optional[str] = None

class EventResponse(BaseModel):
    EventID: int
    EventTitle: str
    StartDateTime: datetime
    EndDateTime: datetime
    EventDescription: Optional[str]
    CreatedBy: int

    class Config:
        from_attributes = True