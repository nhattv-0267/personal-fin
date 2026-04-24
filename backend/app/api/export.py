from fastapi import APIRouter, Depends, HTTPException, Response, Request
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.api.user import get_current_user
from app.db import models
from app.schemas.user import UserOut
from datetime import date, datetime
import csv
import io
from fastapi import Query
import logging
from typing import Optional
router = APIRouter(prefix="/transactions", tags=["transactions"])


def parse_date_str(date_str: str) -> date:
    return datetime.strptime(date_str, "%Y-%m-%d").date()

@router.get("/export")

def export_transactions_csv(
    from_date: str = Query(...),
    to: str = Query(...),
    db: Session = Depends(get_db),
    current_user: UserOut = Depends(get_current_user),
):
    # Log incoming query params for debugging
    logging.basicConfig(level=logging.INFO)
    logging.info(f"from_date={from_date}, to={to}")
    # Parse date
    try:
        from_dt = parse_date_str(from_date)
        to_dt = parse_date_str(to)
    except Exception as e:
        logging.error(f"Date parsing error: {e}")
        raise HTTPException(status_code=400, detail="Invalid date format. Use YYYY-MM-DD.")
    # Query
    q = db.query(models.Transaction).join(models.Category).filter(
        models.Transaction.user_id == current_user.id,
    models.Transaction.date >= from_dt,
        models.Transaction.date <= to_dt,
    )
    txs = q.all()
    # CSV
    output = io.StringIO()
    writer = csv.writer(output, lineterminator='\n')
    writer.writerow(["id", "amount", "type", "date", "description", "category"])
    for tx in txs:
        writer.writerow([
            tx.id,
            int(tx.amount),
            tx.type,
            tx.date.strftime("%Y-%m-%d"),
            tx.description or "",
            tx.category.name if tx.category else ""
        ])
    csv_content = output.getvalue()
    return Response(content=csv_content, media_type="text/csv")
