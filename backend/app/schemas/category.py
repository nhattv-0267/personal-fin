from pydantic import BaseModel, constr
from typing import Optional
from datetime import datetime

from typing import Annotated

class CategoryBase(BaseModel):
    name: Annotated[str, constr(min_length=1, max_length=100)]
    type: Annotated[str, constr(min_length=3, max_length=20)]  # income/expense

class CategoryCreate(CategoryBase):
    pass

class CategoryUpdate(CategoryBase):
    pass

class CategoryOut(CategoryBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True
