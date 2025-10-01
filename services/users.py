
from fastapi import HTTPException, status
from models.user import User
from sqlalchemy.orm import Session
from typing import Optional
from schemas.user import UserRead

def get_user(db: Session, user_id: Optional[int] = None):
    if user_id:
        user = db.query(User).filter(User.id == user_id).first()
        if user:
            return user
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return db.query(User).all()
     
