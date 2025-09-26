from fastapi import APIRouter, status, HTTPException, Depends, FastAPI
from pydantic import ValidationError

from sqlalchemy import select
from common.errors import EmptyQueryResult
from dependecies.session import AsyncSessionDep
from models import FineModel, Driver
from services.fines.schemas.fines import FineResponseSchema, FineCreateResponseSchema, FineListResponseSchema, FineUpdateSchema
from services.fines.query_builder.fines import FineQueryBuilder
from services.drivers.errors import TheNameAlreadyExist, NotFoundResult

fine_router = APIRouter()


@fine_router.post("/fines", status_code=status.HTTP_201_CREATED)
async def create_car(session: AsyncSessionDep, fines: FineCreateResponseSchema, driver: Driver) -> FineResponseSchema:
    try:
        fine = await FineQueryBuilder.create_fine(session, fines, driver)
        return FineResponseSchema(
            id=fine.id,
            reason=fine.reason,
            amount=fine.amount,
            status=fine.status,
            country=fine.country,
            created_at=fine.created_at,
            driver_id=fine.driver_id
        )
    except ValidationError:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST)
    except TheNameAlreadyExist:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="The given name already exists in the Database",)

@fine_router.delete('/fine/{fine_id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_car(session: AsyncSessionDep, fine_id: int):
    try:
        fine = await FineQueryBuilder.delete_fine(session, fine_id)
        return fine
    except NotFoundResult:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)

@fine_router.get('/drivers/{driver_id}/fines')
async def get_fines(session: AsyncSessionDep, driver_id: int ) -> FineListResponseSchema:
    try:
        fines = await FineQueryBuilder.get_fines_by_driver(session, driver_id)
        return FineListResponseSchema(items=fines)
    except EmptyQueryResult:
        raise HTTPException(status_code=status.HTTP_204_NO_CONTENT)
    except NotFoundResult:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)

@fine_router.get('/fines/{fine_id}')
async def get_fine_by_id(session: AsyncSessionDep, driver_id: int) -> FineModel:
    try:
        fine = await FineQueryBuilder.get_fine_by_id(session, driver_id)
        return fine
    except NotFoundResult:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)


