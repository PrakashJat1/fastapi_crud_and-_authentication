from pydantic import BaseModel, ConfigDict
from typing import List, Optional

class ProductBase(BaseModel):
    seller_id : int
    name : str
    price : float
    description : Optional[str] = None
    quantity : int
    
 
class ProductCreate(ProductBase):
    pass


class ProductRead(BaseModel):
    id: int
    name : str
    price : str
    description : str
    created_at: Optional[str] = None
    updated_at: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)