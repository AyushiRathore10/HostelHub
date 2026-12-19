from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import Room, Student
from schemas import RoomCreate, RoomResponse
from typing import List

router = APIRouter(
    prefix="/rooms",
    tags=["Rooms"]
)

# Get all rooms
@router.get("/", response_model=List[RoomResponse])
def get_all_rooms(db: Session = Depends(get_db)):
    rooms = db.query(Room).all()
    return rooms

# Get one room by ID
@router.get("/{room_id}", response_model=RoomResponse)
def get_room(room_id: int, db: Session = Depends(get_db)):
    room = db.query(Room).filter(Room.id == room_id).first()
    if not room:
        raise HTTPException(status_code=404, detail="Room not found!")
    return room

# Create new room
@router.post("/", response_model=RoomResponse)
def create_room(room: RoomCreate, db: Session = Depends(get_db)):
    existing = db.query(Room).filter(Room.room_number == room.room_number).first()
    if existing:
        raise HTTPException(status_code=400, detail="Room number already exists!")
    new_room = Room(
        room_number=room.room_number,
        room_type=room.room_type,
        floor=room.floor,
        capacity=room.capacity,
        price=room.price
    )
    db.add(new_room)
    db.commit()
    db.refresh(new_room)
    return new_room

# Update room
@router.put("/{room_id}", response_model=RoomResponse)
def update_room(room_id: int, updated: RoomCreate, db: Session = Depends(get_db)):
    room = db.query(Room).filter(Room.id == room_id).first()
    if not room:
        raise HTTPException(status_code=404, detail="Room not found!")
    room.room_number = updated.room_number
    room.room_type   = updated.room_type
    room.floor       = updated.floor
    room.capacity    = updated.capacity
    room.price       = updated.price
    db.commit()
    db.refresh(room)
    return room

# Delete room
@router.delete("/{room_id}")
def delete_room(room_id: int, db: Session = Depends(get_db)):
    room = db.query(Room).filter(Room.id == room_id).first()
    if not room:
        raise HTTPException(status_code=404, detail="Room not found!")
    db.delete(room)
    db.commit()
    return {"message": "Room deleted successfully!"}

# Get all students in a room
@router.get("/{room_id}/students")
def get_room_students(room_id: int, db: Session = Depends(get_db)):
    students = db.query(Student).filter(Student.room_id == room_id).all()
    return [{"id": s.id, "full_name": s.full_name, "email": s.email} for s in students]
@router.post("/{room_id}/allocate")
def allocate_room(room_id: int, data: dict, db: Session = Depends(get_db)):
    room = db.query(Room).filter(Room.id == room_id).first()
    if not room:
        raise HTTPException(status_code=404, detail="Room not found!")

    if room.occupied >= room.capacity:
        raise HTTPException(status_code=400, detail="Room is already full!")

    student = db.query(Student).filter(Student.id == data['student_id']).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found!")

    if student.room_id:
        raise HTTPException(status_code=400, detail="Student already has a room assigned!")

    student.room_id = room_id
    room.occupied  += 1

    if room.occupied >= room.capacity:
        room.status = 'Full'

    db.commit()
    return {"message": "Room allocated successfully!"}

# Remove student from room
@router.post("/{room_id}/deallocate")
def deallocate_room(room_id: int, data: dict, db: Session = Depends(get_db)):
    room = db.query(Room).filter(Room.id == room_id).first()
    if not room:
        raise HTTPException(status_code=404, detail="Room not found!")

    student = db.query(Student).filter(Student.id == data['student_id']).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found!")

    student.room_id = None
    room.occupied  -= 1
    room.status     = 'Available'

    db.commit()
    return {"message": "Room deallocated successfully!"}
