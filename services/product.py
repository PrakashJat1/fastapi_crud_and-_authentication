
from fastapi import HTTPException, status
from models.product import Product
from models.user import User
from sqlalchemy.orm import Session
from schemas.product import ProductCreate
from typing import Optional

def get_product(db: Session, product_id: Optional[int] = None):
    if product_id:
        product = db.query(Product).filter(Product.id == product_id).first()
        if product:
            return product
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return db.query(Product).all()
     

def create_product(db: Session,product  : ProductCreate):
    seller = db.query(User).filter(User.id == product.seller_id).first()
    
    if not seller:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail=f"User not present with id {product.seller_id}")
    db_product = Product(**product.model_dump())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product


def delete_product(db: Session, product_id: int):
    product = db.query(Product).filter(Product.id == product_id).first()
    if product:
        db.delete(product)
        db.commit()
        return True
    return False