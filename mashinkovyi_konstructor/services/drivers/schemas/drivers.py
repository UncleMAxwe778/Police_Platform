from logging import lastResort
from typing import List, Optional

from sqlalchemy.orm import Relationship
from sqlmodel import SQLModel, Field



class DriverResponseSchema(SQLModel):
    id: int
    first_name: str = Field(max_length=43)
    last_name: str = Field(max_length=54)
    passport: str
    drivers_license: str

class DriverListResponseSchema(SQLModel):
    items: List[DriverResponseSchema]

class CreateDrive(SQLModel):
    first_name: str = Field(max_length=43)
    last_name: str = Field(max_length=54)
    passport: str
    drivers_license: str

class UpdateDriverSchema(SQLModel):
    first_name: str = Field(max_length=43)
    last_name: str = Field(max_length=54)
    passport: str
    drivers_license: str

