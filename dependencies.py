from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from sqlalchemy.orm import Session
from utils.accounts import has_permission, verify_password
from models.token import TokenData
from database import SessionLocal, engine, Base, get_db
from models.user import User
import os
from typing import List, Optional
from sqlalchemy import or_

Base.metadata.create_all(bind=engine)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/token")

SECRET_KEY = os.getenv('SECRET_KEY')
ALGORITHM = os.getenv('ALGORITHM')

def get_user(db: Session, username: Optional[str] = None,email: Optional[str] = None):
    print(username)
    return db.query(User).filter(or_(User.username == username,User.email == email)).first()

def authenticate_user(db: Session, username: str, password: str):
    user = get_user(db, username)
    if not user:
        return False
    if not verify_password(password, user.password):
        return False
    return user

def get_current_user(db: Session = Depends(get_db), token: str = Depends(oauth2_scheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise credentials_exception
        token_data = TokenData(user_id=user_id)
    except JWTError:
        raise credentials_exception
    user = db.query(User).filter(User.id == token_data.user_id).first()
    if user is None:
        raise credentials_exception
    
    print(user)
    return user

def require_permission(resource: str, action: str):
    def dependency(user: User = Depends(get_current_user)):
        if not has_permission(user.role, resource, action):
            raise HTTPException(status_code=403, detail="Insufficient permissions")
    return Depends(dependency)

def authorized_roles(authorized_roles : List[str]):
    def dependency(user: User = Depends(get_current_user)):
        if user.role not in authorized_roles:
            raise HTTPException(status_code=403, detail="Insufficient permissions")
    return Depends(dependency)