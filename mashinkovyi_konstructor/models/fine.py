from datetime import datetime
from typing import Optional, List

from sqlalchemy import Column, VARCHAR, ForeignKey, DateTime
from sqlmodel import SQLModel, Field, Relationship
from models import Driver

class FineModel(SQLModel, table=True):
    __tablename__ = "fines"

    id: Optional[int] = Field(primary_key=True)
    driver_id: Optional[int] = Field(foreign_key="drivers.id", ondelete="CASCADE")
    reason: Optional[str] = Field(sa_column=Column(VARCHAR(59), nullable=False))
    amount: Optional[float] = Field(nullable=False)
    status: Optional[str] = Field(sa_column=Column(VARCHAR(23), nullable=False))
    country: Optional[str] = Field(sa_column=Column(VARCHAR(15), nullable=False))
    created_at: Optional[datetime] = Field(sa_column=Column(DateTime(timezone=True), nullable=False))

    #Fine <- Driver
    driver: 'Driver' = Relationship(back_populates="fine")
