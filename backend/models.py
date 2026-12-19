from sqlalchemy import Column, Integer, String, Enum, Text, Date, DECIMAL, TIMESTAMP, ForeignKey
from sqlalchemy.sql import func
from database import Base

# ---- Table 1: Users ----
class User(Base):
    __tablename__ = "users"

    id         = Column(Integer, primary_key=True, index=True)
    username   = Column(String(50), unique=True, nullable=False)
    password   = Column(String(255), nullable=False)
    role       = Column(Enum('admin', 'student'), nullable=False)
    created_at = Column(TIMESTAMP, server_default=func.now())

# ---- Table 2: Students ----
class Student(Base):
    __tablename__ = "students"

    id           = Column(Integer, primary_key=True, index=True)
    user_id      = Column(Integer, ForeignKey("users.id"), nullable=False)
    full_name    = Column(String(100), nullable=False)
    email        = Column(String(100), unique=True, nullable=False)
    phone        = Column(String(15))
    address      = Column(Text)
    room_id      = Column(Integer, ForeignKey("rooms.id"))
    joining_date = Column(Date)
    created_at   = Column(TIMESTAMP, server_default=func.now())

# ---- Table 3: Rooms ----
class Room(Base):
    __tablename__ = "rooms"

    id          = Column(Integer, primary_key=True, index=True)
    room_number = Column(String(10), unique=True, nullable=False)
    room_type   = Column(Enum('Single', 'Double', 'Triple'), nullable=False)
    floor       = Column(Integer, nullable=False)
    capacity    = Column(Integer, nullable=False)
    occupied    = Column(Integer, default=0)
    price       = Column(DECIMAL(10, 2), nullable=False)
    status      = Column(Enum('Available', 'Full'), default='Available')
    created_at  = Column(TIMESTAMP, server_default=func.now())

# ---- Table 4: Fees ----
class Fee(Base):
    __tablename__ = "fees"

    id             = Column(Integer, primary_key=True, index=True)
    student_id     = Column(Integer, ForeignKey("students.id"), nullable=False)
    amount         = Column(DECIMAL(10, 2), nullable=False)
    due_date       = Column(Date, nullable=False)
    paid_date      = Column(Date)
    status         = Column(Enum('Paid', 'Unpaid', 'Overdue'), default='Unpaid')
    payment_method = Column(Enum('Cash', 'Online', 'Cheque'))
    created_at     = Column(TIMESTAMP, server_default=func.now())

# ---- Table 5: Complaints ----
class Complaint(Base):
    __tablename__ = "complaints"

    id          = Column(Integer, primary_key=True, index=True)
    student_id  = Column(Integer, ForeignKey("students.id"), nullable=False)
    title       = Column(String(100), nullable=False)
    description = Column(Text, nullable=False)
    category    = Column(Enum('Electrical', 'Plumbing', 'Internet', 'Cleanliness', 'Furniture', 'Food', 'Security', 'Other'), nullable=False)
    status      = Column(Enum('Pending', 'In Progress', 'Resolved'), default='Pending')
    created_at  = Column(TIMESTAMP, server_default=func.now())
    resolved_at = Column(TIMESTAMP)
