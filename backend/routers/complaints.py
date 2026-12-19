from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import Complaint
from schemas import ComplaintCreate, ComplaintResponse
from typing import List

router = APIRouter(
    prefix="/complaints",
    tags=["Complaints"]
)

# 1. GET — Saari Complaints
@router.get("/", response_model=List[ComplaintResponse])
def get_all_complaints(db: Session = Depends(get_db)):
    complaints = db.query(Complaint).all()
    return complaints

# 2. GET — Ek Complaint
@router.get("/{complaint_id}", response_model=ComplaintResponse)
def get_complaint(complaint_id: int, db: Session = Depends(get_db)):
    complaint = db.query(Complaint).filter(Complaint.id == complaint_id).first()
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint nahi mili!")
    return complaint

# 3. POST — Nayi Complaint
@router.post("/", response_model=ComplaintResponse)
def create_complaint(complaint: ComplaintCreate, db: Session = Depends(get_db)):
    new_complaint = Complaint(
        student_id=complaint.student_id,
        title=complaint.title,
        description=complaint.description,
        category=complaint.category
    )
    db.add(new_complaint)
    db.commit()
    db.refresh(new_complaint)
    return new_complaint

# 4. PUT — Complaint Status Update
@router.put("/{complaint_id}", response_model=ComplaintResponse)
def update_complaint(complaint_id: int, updated: ComplaintCreate, db: Session = Depends(get_db)):
    complaint = db.query(Complaint).filter(Complaint.id == complaint_id).first()
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint nahi mili!")
    complaint.title       = updated.title
    complaint.description = updated.description
    complaint.category    = updated.category
    if updated.status:
        complaint.status = updated.status
    db.commit()
    db.refresh(complaint)
    return complaint

# 5. DELETE — Complaint Hatao
@router.delete("/{complaint_id}")
def delete_complaint(complaint_id: int, db: Session = Depends(get_db)):
    complaint = db.query(Complaint).filter(Complaint.id == complaint_id).first()
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint nahi mili!")
    db.delete(complaint)
    db.commit()
    return {"message": "Complaint delete ho gayi!"}
