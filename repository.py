from sqlalchemy import select, update, delete
from sqlalchemy.ext.asyncio import AsyncSession

from schemas.books import SBookAdd
from models.books import BookModel

class BookRepository:

    @classmethod
    async def add_one(cls, data: SBookAdd, session: AsyncSession):
        book_dict = data.model_dump()
        book = BookModel(**book_dict)

        session.add(book)
        await session.commit()
        await session.refresh(book)

        return book

    @classmethod
    async def find_all(
            cls,
            session: AsyncSession,):

        query = select(BookModel)

        result = await session.execute(query)
        books_models = result.scalars().all()
        return books_models

    @classmethod
    async def find_one(
            cls,
            id: int,
            session: AsyncSession):

        query = select(BookModel).where(BookModel.id == id)
        result = await session.execute(query)
        book = result.scalars().first()
        return book

    @classmethod
    async def update(cls, id:int, update_data: dict , session: AsyncSession):
        if not update_data:
            return await session.get(BookModel, id)
        query = update(BookModel).where(BookModel.id==id).values(**update_data).returning(BookModel)
        result = await session.execute(query)
        new_book = result.scalar_one_or_none()
        await session.commit()
        return new_book

    @classmethod
    async def delete(cls, id:int, session: AsyncSession):
        query = delete(BookModel).where(BookModel.id == id).returning(BookModel)

        result = await session.execute(query)
        deleted_book = result.scalar_one_or_none()

        await session.commit()
        return deleted_book


