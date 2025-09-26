from datetime import datetime
from logging import lastResort
from typing import List, Optional

from sqlalchemy.orm import Relationship
from sqlmodel import SQLModel, Field


class FineResponseSchema(SQLModel):
    id: int
    reason: str = Field(max_length=59)
    amount: float
    status: str
    country: str
    created_at: datetime

class FineListResponseSchema(SQLModel):
    items: List[FineResponseSchema]


class FineCreateResponseSchema(SQLModel):
    reason: str
    amount: int
    status: str
    country: str
    created_at: datetime

class FineUpdateSchema(SQLModel):
    reason: Optional[str]
    amount: Optional[float]
    status: Optional[str]
    country: Optional[str]