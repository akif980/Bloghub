from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.database import get_db
from models.users import User
from schemas.users import UserCreate
from core.auth import create_token
from fastapi.security import OAuth2PasswordRequestForm
from core.utils import hash_password, verify_password
from pydantic import BaseModel

# from fastapi import APIRouter, Depends, HTTPException
# from sqlalchemy.orm import Session
# from database import get_db
# from models import User
# from schemas import UserCreate, UserOut
# from utils import hash_password, verify_password
# from auth import create_token
# from pydantic import BaseModel

router = APIRouter(prefix="/users", tags=["Users"])

# SIGNUP
@router.post("/signup")
def signup(user: UserCreate, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.email == user.email).first()
    # existing=db.query(User).filter(User.username == user.username).first()
    if existing:
        raise HTTPException(400, "Email already registered")

    new_user = User(
        username=user.username,
        email=user.email,
        password=user.password,
        role=user.role
        
        
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"msg": "User created"}


# LOGIN
@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == form_data.username).first()

    if not user or user.password != form_data.password:
        raise HTTPException(400, "Invalid credential")

    token = create_token({"user_id": user.id})

    return{"access_token": token, "token_type": "bearer"}