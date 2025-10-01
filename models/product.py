from sqlalchemy import (Column, Integer, Float, String,Boolean,Double,ForeignKey,DateTime,Text,func,Enum)
from sqlalchemy.orm import relationship
from database import Base

class Product(Base):
    __tablename__ = "products"
    
    id = Column(Integer,primary_key=True,index=True)
    seller_id = Column(Integer,ForeignKey('users.id'))
    name = Column(String(255),nullable=False,index=True)
    price = Column(Float,nullable=False)
    description = Column(Text,nullable=True)
    quantity = Column(Integer,default=0)
    created_at = Column(DateTime(timezone=True),server_default=func.now())
    updated_at = Column(DateTime(timezone=True),onupdate=func.now())
    
    seller = relationship('User',back_populates="products")
    
    def __repr__(self):
        return self.name