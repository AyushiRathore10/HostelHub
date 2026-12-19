from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import Student, User
from schemas import StudentCreate, StudentResponse
from auth import hash_password
from typing import List

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)

# Get all students
@router.get("/", response_model=List[StudentResponse])
def get_all_students(db: Session = Depends(get_db)):
    students = db.query(Student).all()
    return students

# Get one student by ID
@router.get("/{student_id}", response_model=StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found!")
    return student

# Create new student — admin use karta hai
@router.post("/", response_model=StudentResponse)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    # Pehle user account banao
    new_user = User(
        username=student.email,
        password=hash_password("Welcome@123"),
        role="student"
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    # Phir student record banao
    new_student = Student(
        user_id=new_user.id,
        full_name=student.full_name,
        email=student.email,
        phone=student.phone,
        address=student.address,
        joining_date=student.joining_date
    )
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student

# Update student
@router.put("/{student_id}", response_model=StudentResponse)
def update_student(student_id: int, updated: StudentCreate, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found!")
    student.full_name = updated.full_name
    student.email     = updated.email
    student.phone     = updated.phone
    student.address   = updated.address
    db.commit()
    db.refresh(student)
    return student

# Delete student
@router.delete("/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found!")

    # Pehle linked fees delete karo
    from models import Fee, Complaint
    db.query(Fee).filter(Fee.student_id == student_id).delete()
    db.query(Complaint).filter(Complaint.student_id == student_id).delete()

    # Phir user delete karo
    from models import User
    db.query(User).filter(User.id == student.user_id).delete()

    # Ab student delete karo
    db.delete(student)
    db.commit()
    return {"message": "Student deleted successfully!"}
