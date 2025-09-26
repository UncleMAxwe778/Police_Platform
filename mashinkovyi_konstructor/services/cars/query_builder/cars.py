from datetime import datetime, timezone
from typing import List, Optional
from fastapi import HTTPException

from sqlmodel import select
from sqlalchemy.orm import selectinload
from sqlalchemy import delete
from dependecies.session import AsyncSessionDep
from models import CarModel, Driver
from common.errors import EmptyQueryResult, RaiseNotFoundResult
from services.cars.schemas.cars import CarCreateResponseSchema,CarResponseSchema
from services.drivers.errors import TheNameAlreadyExist, NotFoundResult


class CarsQueryBuilder:

    @staticmethod
    async def create_car(session: AsyncSessionDep, data: CarCreateResponseSchema, driver: Driver) -> CarModel:
        car = CarModel(
            name_model=data.name_model,
            color=data.color,
            numbers=data.numbers,
            driver_id=driver.id
        )

        session.add(car)
        await session.commit()
        await session.refresh(car)
        return car

    @staticmethod
    async def get_cars_by_driver(session: AsyncSessionDep, driver_id: int) -> List[CarModel]:
        result = await session.execute(select(CarModel).where(CarModel.driver_id == driver_id))
        return result.scalars().all()


    @staticmethod
    async def delete_car(session: AsyncSessionDep, car_id: int) -> None:
        car = await session.get(CarModel, car_id)
        if not car:
            raise HTTPException(status_code=404, detail="Car not found")

        await session.delete(car)
        await session.commit()