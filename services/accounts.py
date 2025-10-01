from schemas.user import UserCreate, UserRead
from sqlalchemy.orm import Session
from database import get_db
from models.user import User
from fastapi import HTTPException, status
from utils.accounts import get_password_hash, verify_password, create_access_token
from dependencies import SECRET_KEY, ALGORITHM, get_user
import os

ACCESS_TOKEN_EXPIRE_MINUTES = os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES")

async def register_user(db: Session, user: UserCreate):
    db_user_exists = get_user(db, username=user.username,email=user.email)
    if db_user_exists: 
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Username or email already registered")    
    user.password = get_password_hash(user.password)
    db_user = User(**user.model_dump())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

async def login_user(db: Session, username: str, password: str):
    user = get_user(db, username=username)
    # print(user)
    if not user or not verify_password(plain_password=password, hashed_password=user.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid username or password")
    access_token = create_access_token(data={"sub": str(user.id)}, expires_delta=ACCESS_TOKEN_EXPIRE_MINUTES)
    return {"access_token": access_token, "username": user.username}

