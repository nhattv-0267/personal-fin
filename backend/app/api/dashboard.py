
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.api.user import get_current_user
from app.db import models
from app.schemas.user import UserOut
from datetime import date, datetime
from typing import Dict, Any

router = APIRouter(prefix="/dashboard", tags=["dashboard"])



from typing import Tuple

def parse_month_str(month: str) -> Tuple[date, date]:
    year, mon = map(int, month.split("-"))
    start_date = date(year, mon, 1)
    if mon == 12:
        end_date = date(year + 1, 1, 1)
    else:
        end_date = date(year, mon + 1, 1)
    return start_date, end_date



@router.get("/summary")
def get_dashboard_summary(
    month: str,
    db: Session = Depends(get_db),
    current_user: UserOut = Depends(get_current_user),
) -> Dict[str, Any]:
    try:
        start_date, end_date = parse_month_str(month)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid month format. Use YYYY-MM.")

    # Query all transactions for user in month
    txs = db.query(models.Transaction).join(models.Category).filter(
        models.Transaction.user_id == current_user.id,
        models.Transaction.date >= start_date,
        models.Transaction.date < end_date,
    ).all()

    total_income = 0
    total_expense = 0
    by_category = {"income": {}, "expense": {}}
    for tx in txs:
        amt = float(tx.amount)
        cat_type = tx.type
        cat_name = tx.category.name if tx.category else "Unknown"
        if cat_type == "income":
            total_income += amt
            by_category["income"].setdefault(cat_name, 0)
            by_category["income"][cat_name] += amt
        elif cat_type == "expense":
            total_expense += amt
            by_category["expense"].setdefault(cat_name, 0)
            by_category["expense"][cat_name] += amt

    net_balance = total_income - total_expense
    return {
        "total_income": int(total_income),
        "total_expense": int(total_expense),
        "net_balance": int(net_balance),
        "by_category": by_category
    }
