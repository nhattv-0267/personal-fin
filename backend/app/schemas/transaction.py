from pydantic import BaseModel, Field, field_serializer
import typing as t
from datetime import date, datetime


class TransactionBase(BaseModel):
    amount: float = Field(..., gt=0)
    type: str = Field(..., pattern="^(income|expense)$")
    date: date
    description: t.Optional[str] = None
    category_id: int

    @field_serializer('date')
    def serialize_date(self, v):
        if isinstance(v, (date, datetime)):
            return v.isoformat()
        return v


class TransactionCreate(TransactionBase):
    pass

from typing import Annotated

class TransactionUpdate(BaseModel):
    amount: t.Optional[float] = Field(None, gt=0)
    type: t.Optional[str] = Field(None, pattern="^(income|expense)$")
    date: Annotated[t.Optional[date], Field(default=None)] = None
    description: t.Optional[str] = None
    category_id: t.Optional[int] = None




class TransactionOut(TransactionBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime

    @field_serializer('created_at', 'updated_at')
    def serialize_datetimes(self, v):
        if isinstance(v, datetime):
            return v.isoformat()
        return v

    class Config:
        orm_mode = True
