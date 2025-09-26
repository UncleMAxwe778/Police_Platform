from datetime import datetime
from typing import Optional, List

from sqlalchemy import Column, VARCHAR, DateTime
from sqlmodel import SQLModel, Field, Relationship


class Driver(SQLModel, table=True):
    __tablename__ = 'drivers'

    id: Optional[int] = Field(primary_key=True)
    first_name: Optional[str] = Field(sa_column=Column(VARCHAR(43), nullable=False, unique=True))
    last_name: Optional[str] = Field(sa_column=Column(VARCHAR(54), nullable=False, unique=True))
    passport: Optional[str] = Field(nullable=False)
    drivers_license: Optional[str] = Field(nullable=False)

     # driver's cars which he has in session
    cars: List['CarModel'] = Relationship(back_populates="driver") # one to many | driver -> car

    # driver's fines which get through police officer
    fine: List['FineModel'] = Relationship(back_populates="driver")

