from pydantic import BaseModel, ConfigDict
from typing import List, Optional
from models.user import UserRole


class UserCreate(BaseModel):
    username: str
    email: str
    password: str
    role : Optional[str] = UserRole.CUSTOMER
     

class UserRead(BaseModel):
    id: int
    username: str
    email: str
    password: str
    role : str
    is_active: bool
    is_superuser: bool

    model_config = ConfigDict(from_attributes=True) 
