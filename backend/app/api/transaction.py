from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.db.session import get_db
from app.db.models import Transaction, Category
from app.schemas.transaction import TransactionCreate, TransactionUpdate, TransactionOut
from app.api.user import get_current_user
from app.db.models import User
from datetime import datetime, date as date_cls
def parse_date_str(date_str: str) -> date_cls:
    return date_cls.fromisoformat(date_str)

router = APIRouter(prefix="/transactions", tags=["transactions"])

@router.post("/", response_model=TransactionOut)
def create_transaction(payload: TransactionCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    category = db.query(Category).filter_by(id=payload.category_id, user_id=current_user.id).first()
    if not category:
        raise HTTPException(status_code=400, detail="Invalid category")
    payload_dict = payload.dict()
    # Parse date string to date object
    try:
        payload_dict["date"] = parse_date_str(payload_dict["date"])
    except Exception:
        raise HTTPException(status_code=422, detail="Invalid date format, must be YYYY-MM-DD")
    tr = Transaction(**payload_dict, user_id=current_user.id, created_at=datetime.utcnow(), updated_at=datetime.utcnow())
    db.add(tr)
    db.commit()
    db.refresh(tr)
    return tr

@router.get("/", response_model=List[TransactionOut])
def list_transactions(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return db.query(Transaction).filter_by(user_id=current_user.id).all()

@router.get("/{transaction_id}", response_model=TransactionOut)
def get_transaction(transaction_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    tr = db.query(Transaction).filter_by(id=transaction_id).first()
    if not tr:
        raise HTTPException(status_code=404, detail="Not found")
    if tr.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Forbidden")
    return tr

@router.put("/{transaction_id}", response_model=TransactionOut)
def update_transaction(transaction_id: int, payload: TransactionUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    tr = db.query(Transaction).filter_by(id=transaction_id).first()
    if not tr:
        raise HTTPException(status_code=404, detail="Not found")
    if tr.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Forbidden")
    update_data = payload.dict(exclude_unset=True)
    if "date" in update_data and update_data["date"] is not None:
        try:
            update_data["date"] = parse_date_str(update_data["date"])
        except Exception:
            raise HTTPException(status_code=422, detail="Invalid date format, must be YYYY-MM-DD")
    for k, v in update_data.items():
        setattr(tr, k, v)
    tr.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(tr)
    return tr

@router.delete("/{transaction_id}")
def delete_transaction(transaction_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    tr = db.query(Transaction).filter_by(id=transaction_id).first()
    if not tr:
        raise HTTPException(status_code=404, detail="Not found")
    if tr.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Forbidden")
    db.delete(tr)
    db.commit()
    return {"detail": "Deleted"}
