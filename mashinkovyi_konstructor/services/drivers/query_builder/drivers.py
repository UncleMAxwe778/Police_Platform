from typing import List, Optional
from fastapi import HTTPException

from sqlmodel import select
from sqlalchemy import delete
from dependecies.session import AsyncSessionDep
from models import Driver
from common.errors import EmptyQueryResult, RaiseNotFoundResult
from services.drivers.errors import NotFoundResult
from services.drivers.schemas.drivers import CreateDrive, DriverResponseSchema, UpdateDriverSchema

class DriverQueryBuilder:

    @staticmethod
    async def get_drivers(session: AsyncSessionDep) -> List[Driver]:
        query = select(Driver)
        result = await session.execute(query)
        drivers = result.scalars().all()
        if not drivers:
            raise EmptyQueryResult
        return drivers

    @staticmethod
    async def post_driver(session: AsyncSessionDep, driver_data=CreateDrive) -> DriverResponseSchema:
        driver = Driver(**driver_data.model_dump())
        session.add(driver)
        await session.commit()
        await session.refresh(driver)
        return DriverResponseSchema.model_validate(driver)

    @staticmethod
    async def get_driver_by_id(session: AsyncSessionDep, driver_id: int):
        query = select(Driver).where(Driver.id == driver_id)
        query_result = await session.execute(query)
        driver = query_result.scalar()
        if driver is None:
            raise NotFoundResult(f" Not founded id:{driver_id}")
        return driver


    @staticmethod
    async def delete_driver(session: AsyncSessionDep, id: int):
        driver = await DriverQueryBuilder.get_driver_by_id(session, driver_id=id)
        if not driver:
            raise NotFoundResult
        query = delete(Driver).where(Driver.id == driver.id)
        await session.execute(query)
        await session.commit()
        return driver


    @staticmethod
    async def put_driver(session: AsyncSessionDep, driver_id: int, driver_update: UpdateDriverSchema):
        db_driver = await session.get(Driver, driver_id )
        if not db_driver:
            raise RaiseNotFoundResult
        db_driver.first_name = driver_update.first_name
        db_driver.last_name = driver_update.last_name
        db_driver.passport = driver_update.passport
        db_driver.drivers_license = driver_update.drivers_license
        await session.commit()
        await session.refresh(db_driver)
        return db_driver



