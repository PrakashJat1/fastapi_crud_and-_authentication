from sqlalchemy import (Column, Integer, Float, String,Boolean,Double,ForeignKey,DateTime,Text,func,Enum)
from sqlalchemy.orm import relationship
from database import Base
from enum import Enum as PyEnum

class UserRole(str,PyEnum):
    CUSTOMER = "customer"
    SELLER = "seller"
    ADMIN = "admin"


class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer,primary_key=True,index=True)
    username = Column(String(255),unique=True,index=True,nullable=False)
    email = Column(String(255),unique=True,nullable=False)
    password = Column(String(255),nullable=False)
    role = Column(Enum(UserRole, name="userrole"), default=UserRole.CUSTOMER, nullable=False)
    is_active = Column(Boolean, default=True)
    is_superuser = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    products = relationship('Product',back_populates="seller")
    
    def __repr__(self):
        return self.username
