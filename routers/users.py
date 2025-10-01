from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from dependencies import get_current_user, require_permission, authorized_roles
from schemas.user import UserCreate, UserRead
from services import users as user_service
from models.user import User, UserRole

#RBAC1
# router = APIRouter(prefix="/users",tags=["users"],dependencies=[require_permission('users','read')])

#RBAC2
router = APIRouter(prefix="/users",tags=["users"],dependencies=[authorized_roles([UserRole.ADMIN])])

@router.get('/{user_id}',response_model=UserRead)
def get_user(db : Session = Depends(get_db), user_id = int):
    return user_service.get_user(db,user_id)
    


# @router.get("/", response_model=List[UserRead],dependencies=[require_permission('users','read')])
@router.get("/", response_model=List[UserRead])
def get_all_users(db : Session = Depends(get_db)):
    users = user_service.get_user(db)
    return users
