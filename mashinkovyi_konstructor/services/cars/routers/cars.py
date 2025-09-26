from fastapi import APIRouter, status, HTTPException, Depends, FastAPI
from pydantic import ValidationError

from sqlalchemy import select
from common.errors import EmptyQueryResult
from dependecies.session import AsyncSessionDep
from models import CarModel, Driver
from services.cars.query_builder.cars import CarsQueryBuilder
from services.cars.schemas.cars import CarResponseSchema, CarListResponseSchema,CarCreateResponseSchema
from services.drivers.errors import TheNameAlreadyExist, NotFoundResult

car_router = APIRouter()

@car_router.get("/drivers/{driver_id}/cars")
async def get_cars(session: AsyncSessionDep, driver_id: int ) -> CarListResponseSchema:
    try:
        cars = await CarsQueryBuilder.get_cars_by_driver(session, driver_id)
        return CarListResponseSchema(items=cars)
    except EmptyQueryResult:
        raise HTTPException(status_code=status.HTTP_204_NO_CONTENT)
    except NotFoundResult:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)



@car_router.post("/cars", status_code=status.HTTP_201_CREATED)
async def create_car(session: AsyncSessionDep, cars: CarCreateResponseSchema, driver: Driver) -> CarResponseSchema:
    try:
        car = await CarsQueryBuilder.create_car(session, cars, driver)
        return CarResponseSchema(
            id=car.id,
            name_model=car.name_model,
            color=car.color,
            numbers=car.numbers,
            driver_id=car.driver_id
        )
    except ValidationError:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST)
    except TheNameAlreadyExist:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The given name already exists in the Database",)




@car_router.delete('/car/{car_id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_car(session: AsyncSessionDep, car_id: int):
    try:
        car = await CarsQueryBuilder.delete_car(session, car_id)
        return car
    except NotFoundResult:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)