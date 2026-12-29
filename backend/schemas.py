from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import date, datetime

# ─────────────────────────────────────
# USER SCHEMAS
# ─────────────────────────────────────

class UserLogin(BaseModel):
    username: str
    password: str

class UserCreate(BaseModel):
    username: str
    password: str
    role: str

class UserResponse(BaseModel):
    id: int
    username: str
    role: str
    created_at: datetime

    class Config:
        from_attributes = True

# ─────────────────────────────────────
# STUDENT SCHEMAS
# ─────────────────────────────────────

class StudentCreate(BaseModel):
    full_name: str
    email: EmailStr
    phone: Optional[str] = None
    address: Optional[str] = None
    joining_date: Optional[date] = None

class StudentResponse(BaseModel):
    id: int
    user_id: int
    full_name: str
    email: str
    phone: Optional[str]
    address: Optional[str]
    room_id: Optional[int]
    joining_date: Optional[date]
    created_at: datetime

    class Config:
        from_attributes = True

# ─────────────────────────────────────
# ROOM SCHEMAS
# ─────────────────────────────────────

class RoomCreate(BaseModel):
    room_number: str
    room_type: str
    floor: int
    capacity: int
    price: float

class RoomResponse(BaseModel):
    id: int
    room_number: str
    room_type: str
    floor: int
    capacity: int
    occupied: int
    price: float
    status: str
    created_at: datetime

    class Config:
        from_attributes = True

# ─────────────────────────────────────
# FEE SCHEMAS
# ─────────────────────────────────────

class FeeCreate(BaseModel):
    student_id: int
    amount: float
    due_date: date
    status: Optional[str] = "Unpaid"
    payment_method: Optional[str] = None
    paid_date: Optional[date] = None

class FeeResponse(BaseModel):
    id: int
    student_id: int
    amount: float
    due_date: date
    paid_date: Optional[date]
    status: str
    payment_method: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True

# ─────────────────────────────────────
# COMPLAINT SCHEMAS
# ─────────────────────────────────────

class ComplaintCreate(BaseModel):
    student_id: int
    title: str
    description: str
    category: str
    status: Optional[str] = "Pending"

class ComplaintResponse(BaseModel):
    id: int
    student_id: int
    title: str
    description: str
    category: str
    status: str
    created_at: datetime
    resolved_at: Optional[datetime]

    class Config:
        from_attributes = True

# ─────────────────────────────────────
# TOKEN SCHEMA
# ─────────────────────────────────────

class Token(BaseModel):
    access_token: str
    token_type: str
    role: str
