from fastapi import FastAPI
from contextlib import asynccontextmanager

from database import engine, Model
from routers.books import router as book_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Model.metadata.create_all)

    print("База данных готова к работе")

    yield

    print("Выключение сервера")


app = FastAPI(
    lifespan=lifespan,
    title="My Library",
    description="Учебный проект на FastAPI",
    version="1.0.0"
)

app.include_router(book_router)



