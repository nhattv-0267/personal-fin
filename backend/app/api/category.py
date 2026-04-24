from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.db.models import Category, User
from app.schemas.category import CategoryCreate, CategoryUpdate, CategoryOut
from typing import List
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
import os

router = APIRouter(prefix="/categories", tags=["categories"])


from app.core.config import SECRET_KEY, ALGORITHM

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

from app.api.user import get_current_user

@router.post("/", response_model=CategoryOut)
def create_category(category_in: CategoryCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    if not category_in.name or category_in.type not in ("income", "expense"):
        raise HTTPException(status_code=422, detail="Invalid category data")
    category = Category(name=category_in.name, type=category_in.type, user_id=user.id)
    db.add(category)
    db.commit()
    db.refresh(category)
    return category

@router.get("/", response_model=List[CategoryOut])
def list_categories(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return db.query(Category).filter(Category.user_id == user.id).all()

@router.put("/{cat_id}", response_model=CategoryOut)
def update_category(cat_id: int, category_in: CategoryUpdate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    category = db.query(Category).filter(Category.id == cat_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    if category.user_id != user.id:
        raise HTTPException(status_code=403, detail="Permission denied")
    if not category_in.name or category_in.type not in ("income", "expense"):
        raise HTTPException(status_code=422, detail="Invalid category data")
    category.name = category_in.name
    category.type = category_in.type
    db.commit()
    db.refresh(category)
    return category

@router.delete("/{cat_id}")
def delete_category(cat_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    category = db.query(Category).filter(Category.id == cat_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    if category.user_id != user.id:
        raise HTTPException(status_code=403, detail="Permission denied")
    db.delete(category)
    db.commit()
    return {"message": "Category deleted"}
