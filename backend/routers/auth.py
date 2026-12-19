from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import User, Student
from schemas import UserLogin, Token
from auth import verify_password, create_access_token, hash_password
from email_service import send_welcome_email

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

# Login endpoint
@router.post("/login", response_model=Token)
def login(user: UserLogin, db: Session = Depends(get_db)):

    # Database mein user dhundo
    db_user = db.query(User).filter(User.username == user.username).first()

    if not db_user:
        raise HTTPException(status_code=401, detail="Username is incorrect!")

    if not verify_password(user.password, db_user.password):
        raise HTTPException(status_code=401, detail="Password is incorrect!")

    # JWT token banao
    token = create_access_token(data={
        "sub": db_user.username,
        "role": db_user.role
    })

    return {
        "access_token": token,
        "token_type": "bearer",
        "role": db_user.role
    }


# Register endpoint — sirf students ke liye
@router.post("/register")
def register(data: dict, db: Session = Depends(get_db)):

    # Check karo yeh email pehle se registered toh nahi
    existing = db.query(User).filter(User.username == data['email']).first()
    if existing:
        raise HTTPException(status_code=400, detail="This email is already registered!")

    # Pehle User table mein entry banao
    new_user = User(
        username=data['email'],
        password=hash_password(data['password']),
        role="student"
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    # Phir Student table mein entry banao
    new_student = Student(
        user_id=new_user.id,
        full_name=data['full_name'],
        email=data['email'],
        phone=data.get('phone', ''),
        address=data.get('address', ''),
        joining_date=None
    )
    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    # Registration ke baad welcome email bhejo
    send_welcome_email(
        to_email=data['email'],
        full_name=data['full_name'],
        username=data['email'],
        password=data['password']
    )

    return {"message": "Account created successfully! Please check your email.", "success": True}
