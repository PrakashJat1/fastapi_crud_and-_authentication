from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from schemas.product import ProductRead, ProductCreate
import services.product as product_service

router = APIRouter(prefix="/products", tags=["products"])

@router.get('/{product_id}',response_model=ProductRead)
def get_product(db : Session = Depends(get_db), product_id = int):
    return product_service.get_product(db,product_id)
    

@router.get("/", response_model=List[ProductRead])
def get_all_products(db : Session = Depends(get_db)):
    products = product_service.get_product(db)
    return products

@router.post("/", response_model=ProductRead)
def create_product(db: Session = Depends(get_db), product: ProductCreate = None):
    return product_service.create_product(db, product)

@router.delete("/{product_id}")
def delete_product(db: Session = Depends(get_db), product_id: int = None):
    success = product_service.delete_product(db, product_id)
    if success:
        return {"detail": "Product deleted successfully"}
    return {"detail": "Product not found"}

 
    
    