from fastapi import APIRouter, status, HTTPException, Depends, FastAPI

from sqlalchemy import select
from common.errors import EmptyQueryResult, NotFoundResult
from dependecies.session import AsyncSessionDep
from models import Driver
from services.drivers.query_builder.drivers import DriverQueryBuilder
from services.drivers.schemas.drivers import DriverResponseSchema, DriverListResponseSchema,CreateDrive, UpdateDriverSchema
from services.drivers.errors import TheNameAlreadyExist
from sqlalchemy.exc import IntegrityError
from asyncpg.exceptions import UniqueViolationError


driver_router = APIRouter()


@driver_router.get('/drivers')
async def get_drivers(session: AsyncSessionDep) -> DriverListResponseSchema:
    try:
        driver = await DriverQueryBuilder.get_drivers(session)
        return DriverListResponseSchema(items=driver)
    except EmptyQueryResult:
        raise HTTPException(status_code=status.HTTP_204_NO_CONTENT)


@driver_router.post('/drivers', status_code=status.HTTP_201_CREATED)
async def post_driver(session: AsyncSessionDep, data: CreateDrive):
    return await DriverQueryBuilder.post_driver(session, data)



@driver_router.get('/drivers/{id}')
async def get_actors_by_id(session: AsyncSessionDep, id: int) -> Driver:
    try:
        driver = await DriverQueryBuilder.get_driver_by_id(session, id)
        return driver
    except NotFoundResult:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)


@driver_router.delete('/driver/{driver_id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_driver(session: AsyncSessionDep, id: int):
    try:
        driver = await DriverQueryBuilder.delete_driver(session, id)
        return driver
    except NotFoundResult:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)


@driver_router.put('/driver/{driver_id}')
async def put_driver(session: AsyncSessionDep, driver_id: int, driver_data: UpdateDriverSchema) -> DriverResponseSchema:
    try:
        driver = await DriverQueryBuilder.put_driver(session=session, driver_id=driver_id, driver_update=driver_data)
        return DriverResponseSchema(**driver.model_dump())
    except NotFoundResult as e:
        return HTTPException(status_code=status.HTTP_404_NOT_FOUND, Detail=str(e))
    except TheNameAlreadyExist as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))








