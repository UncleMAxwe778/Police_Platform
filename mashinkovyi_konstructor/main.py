from contextlib import asynccontextmanager

from fastapi import FastAPI

from common.settings import Settings
from db.database import Database
from services.drivers.routers.drivers import driver_router
from services.cars.routers.cars import car_router
from services.fines.routes.fines import fine_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    database = Database(settings=Settings())
    yield
    await database.dispose(close=False)


app = FastAPI(lifespan=lifespan)


app.include_router(driver_router, tags=['drivers'])
app.include_router(car_router, tags=['cars'])
app.include_router(fine_router, tags=['fines'])