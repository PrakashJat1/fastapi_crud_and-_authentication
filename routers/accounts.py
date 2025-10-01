from sqlalchemy.orm import Session
from database import get_db
from models.user import User
from schemas.user import UserCreate, UserRead
from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from dependencies import authenticate_user
import services.accounts as accounts_service


router = APIRouter(prefix="/accounts",tags=['accounts'])

@router.post('/register',response_model=UserRead)
async def register_user(db: Session = Depends(get_db), user: UserCreate = None):
    return await accounts_service.register_user(db, user)


@router.post('/login')
async def login_user(db : Session = Depends(get_db), username: str = None, password: str = None):
    return await accounts_service.login_user(db, username, password)