from logging import lastResort
from typing import List, Optional

from sqlmodel import SQLModel, Field, Relationship
from services.drivers.schemas.drivers import DriverResponseSchema

class CarResponseSchema(SQLModel):
    id: int
    name_model: str = Field(max_length=57)
    color: str
    numbers: Optional[str]


class CarListResponseSchema(SQLModel):
    items: List[CarResponseSchema]

class CarCreateResponseSchema(SQLModel):
    name_model: str
    color: str
    numbers: str

