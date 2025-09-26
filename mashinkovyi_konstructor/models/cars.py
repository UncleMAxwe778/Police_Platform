from typing import Optional, List

from sqlalchemy import Column, VARCHAR
from sqlmodel import SQLModel, Field, Relationship
from models import Driver


class CarModel(SQLModel, table=True):
    __tablename__ = 'cars_table'

    id: Optional[int] = Field(primary_key=True)
    name_model: Optional[str] = Field(sa_column=Column(VARCHAR(57),  nullable=False))
    color: Optional[str] = Field(sa_column=Column(VARCHAR(41)))
    numbers: Optional[str] = Field(sa_column=Column(VARCHAR(56), nullable=False))

    # Of drivers
    driver_id: int = Field(foreign_key='drivers.id', nullable=False)
    driver: Driver = Relationship(back_populates='cars')

    #Of Fine
    # fines: List["Fine"] = Relationship(back_populates="car")

