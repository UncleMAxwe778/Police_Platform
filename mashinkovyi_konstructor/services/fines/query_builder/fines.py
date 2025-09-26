from datetime import datetime, timezone
from typing import List, Optional
from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError

from sqlmodel import select
from sqlalchemy import delete
from dependecies.session import AsyncSessionDep
from models import Driver, FineModel
from common.errors import EmptyQueryResult, RaiseNotFoundResult
from services.drivers.errors import NotFoundResult, TheNameAlreadyExist
from services.fines.schemas.fines import FineResponseSchema, FineCreateResponseSchema, FineUpdateSchema

class FineQueryBuilder:

    @staticmethod
    async def create_fine(session: AsyncSessionDep, fine_data: FineCreateResponseSchema, driver: Driver) -> FineModel:
        fine = FineModel(
            reason=fine_data.reason,
            amount=fine_data.amount,
            status=fine_data.status,
            country=fine_data.country,
            driver_id=driver.id
        )
        timestamp = datetime.now(timezone.utc)
        fine.created_at = timestamp


        session.add(fine)
        await session.commit()
        await session.refresh(fine)
        return fine

    @staticmethod
    async def delete_fine(session: AsyncSessionDep, fine_id: int) -> None:
        fine = await session.get(FineModel, fine_id)
        if not fine:
            raise HTTPException(status_code=404, detail="Fine is not founded")

        await session.delete(fine)
        await session.commit()

    @staticmethod
    async def get_fines_by_driver(session: AsyncSessionDep, driver_id: int) -> List[FineModel]:
        result = await session.execute(select(FineModel).where(FineModel.driver_id == driver_id))
        return result.scalars().all()

    @staticmethod
    async def get_fine_by_id(session: AsyncSessionDep, fine_id: int) -> FineModel:
        query = select(FineModel).where(FineModel.id == fine_id)
        query_result = await session.execute(query)
        fine = query_result.scalar()
        if fine is None:
            raise NotFoundResult(f"Failed to get fine with id {fine_id}")
        return fine






