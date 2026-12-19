from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import Fee
from schemas import FeeCreate, FeeResponse
from typing import List

router = APIRouter(
    prefix="/fees",
    tags=["Fees"]
)

# Get all fees
@router.get("/", response_model=List[FeeResponse])
def get_all_fees(db: Session = Depends(get_db)):
    fees = db.query(Fee).all()
    return fees

# Get one fee record by ID
@router.get("/{fee_id}", response_model=FeeResponse)
def get_fee(fee_id: int, db: Session = Depends(get_db)):
    fee = db.query(Fee).filter(Fee.id == fee_id).first()
    if not fee:
        raise HTTPException(status_code=404, detail="Fee record not found!")
    return fee

# Create new fee record
@router.post("/", response_model=FeeResponse)
def create_fee(fee: FeeCreate, db: Session = Depends(get_db)):
    new_fee = Fee(
        student_id=fee.student_id,
        amount=fee.amount,
        due_date=fee.due_date
    )
    db.add(new_fee)
    db.commit()
    db.refresh(new_fee)
    return new_fee

# Update fee — payment mark karne ke liye
@router.put("/{fee_id}", response_model=FeeResponse)
def update_fee(fee_id: int, updated: FeeCreate, db: Session = Depends(get_db)):
    fee = db.query(Fee).filter(Fee.id == fee_id).first()
    if not fee:
        raise HTTPException(status_code=404, detail="Fee record not found!")
    fee.amount     = updated.amount
    fee.due_date   = updated.due_date
    fee.student_id = updated.student_id
    if updated.status:
        fee.status = updated.status
    if updated.payment_method:
        fee.payment_method = updated.payment_method
    if updated.paid_date:
        fee.paid_date = updated.paid_date
    db.commit()
    db.refresh(fee)
    return fee

# Delete fee record
@router.delete("/{fee_id}")
def delete_fee(fee_id: int, db: Session = Depends(get_db)):
    fee = db.query(Fee).filter(Fee.id == fee_id).first()
    if not fee:
        raise HTTPException(status_code=404, detail="Fee record not found!")
    db.delete(fee)
    db.commit()
    return {"message": "Fee record deleted successfully!"}
