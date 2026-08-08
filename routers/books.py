from fastapi import APIRouter, status, HTTPException

from schemas.books import SBookAdd, SBookUpdate
from database import SessionDep
from repository import BookRepository


router = APIRouter(
    prefix="/books",
    tags=["Книги"]
)


@router.post("", status_code=status.HTTP_201_CREATED)
async def create_book(
        book: SBookAdd,
        session: SessionDep):

    book_model = await BookRepository.add_one(book, session)
    return book_model


@router.get("", status_code=status.HTTP_200_OK)
async def get_books(session: SessionDep):
    books = await BookRepository.find_all(session)
    return books


@router.get("/{book_id}", status_code=status.HTTP_200_OK)
async def get_book(book_id:int, session: SessionDep):
    book = await BookRepository.find_one(book_id, session)
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return book


@router.put("/{book_id}", status_code=status.HTTP_200_OK)
async def update_book(book_id, book:SBookAdd, session: SessionDep):
    book = book.model_dump()
    new_book = await BookRepository.update(book_id, book, session)
    if not new_book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return new_book


@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id:int, session: SessionDep):
    deleted_book = await BookRepository.delete(book_id, session)
    if not deleted_book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return deleted_book


@router.patch("/{book_id}", status_code=status.HTTP_200_OK)
async def edit_book(book_id: int, book: SBookUpdate, session: SessionDep):
    updated_data = book.model_dump(exclude_unset=True)
    edited_book = await BookRepository.update(book_id, updated_data, session)
    if not edit_book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return edited_book










