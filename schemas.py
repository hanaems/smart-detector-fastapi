from pydantic import BaseModel, EmailStr
from typing import Optional, List

# ── User ──────────────────────────────────────────────────────────────────
class UserBase(BaseModel):
    nom: str
    email: str
    actif: Optional[bool] = True

class UserCreate(UserBase):
    pass

class UserUpdate(BaseModel):
    nom: Optional[str] = None
    email: Optional[str] = None
    actif: Optional[bool] = None

class UserResponse(UserBase):
    id: int

    class Config:
        from_attributes = True

# ── Capture ───────────────────────────────────────────────────────────────
class CaptureBase(BaseModel):
    label: str
    score: float
    time: Optional[str] = ""
    location: Optional[str] = ""
    inference_time: Optional[int] = 0

class CaptureCreate(CaptureBase):
    user_id: int

class CaptureResponse(CaptureBase):
    id: int
    user_id: int

    class Config:
        from_attributes = True
