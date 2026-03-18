from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel  # ⭐ ADD THIS IMPORT

from app.services.database import SessionLocal, User
from app.security.hashing import hash_password, verify_password
from app.security.token import create_access_token

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ⭐ ADD THIS MODEL
class UserCredentials(BaseModel):
    email: str
    password: str


# ⭐ UPDATE PARAMETERS TO USE THE MODEL
@router.post("/signup")
def signup(user_data: UserCredentials, db: Session = Depends(get_db)):

    # Access using user_data.email and user_data.password
    user = db.query(User).filter(User.email == user_data.email).first()

    if user:
        raise HTTPException(status_code=400, detail="User already exists")

    new_user = User(
        email=user_data.email,
        password=hash_password(user_data.password)
    )

    db.add(new_user)
    db.commit()

    return {"message": "User created successfully"}


# ⭐ UPDATE PARAMETERS TO USE THE MODEL
@router.post("/login")
def login(user_data: UserCredentials, db: Session = Depends(get_db)):

    user = db.query(User).filter(User.email == user_data.email).first()

    if not user:
        raise HTTPException(status_code=400, detail="Invalid email")

    if not verify_password(user_data.password, user.password):
        raise HTTPException(status_code=400, detail="Invalid password")

    token = create_access_token({"user_id": user.id})

    return {
        "access_token": token,
        "token_type": "bearer"
    }