from fastapi import APIRouter, Depends, Form, Query
from app.database.models.models import User
from app.database.models.models import Book
from app.database.models.models import Favourite
from app.security.oauth import get_current_user
from sqlalchemy import select, insert, delete, update, and_
from app.database.connector import get_session
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi.responses import JSONResponse
from fastapi import HTTPException

router = APIRouter()

@router.get("/api/favourites/get")
async def get_favourites(user: User = Depends(get_current_user), session: AsyncSession = Depends(get_session)):
    try:
        # Проверяем наличие записей для текущего пользователя
        query_check = select(Favourite).where(Favourite.user_id == user.id)
        result_check = await session.execute(query_check)
        favourites_exist = result_check.scalars().all()

        if not favourites_exist:
            return JSONResponse(content={"message": "No favourites found for this user."})

        query = (
            select(Favourite, Book)
            .join(Book, Favourite.book_id == Book.id)
            .where(Favourite.user_id == user.id)
        )
        
        result = await session.execute(query)
        favourites_list = [
            {
                "favourite_id": fav.id,
                "book_id": fav.book_id,
                "user_id": fav.user_id,
                "book_title": book.name,
                "book_author": book.author,
                "book_year": book.year,
                "book_img": book.img,
            }
            for fav, book in result.all()
        ]

        return JSONResponse(content=favourites_list)



    except Exception as e:
        print(f"An error occurred: {e}")
        raise HTTPException(status_code=500, detail=f"An error occurred: {e}")


@router.get("/api/books/get")
async def get_books(session: AsyncSession = Depends(get_session)):
    query = (
        select(Book)
    )
    result = await session.execute(query)
    books = result.scalars().all()
    books_arr = [book.to_dict() for book in books] 
    return (
        JSONResponse(content=books_arr)
    )


@router.get("/api/book/get")
async def get_books(book_id: int = Query(...), session: AsyncSession = Depends(get_session)):
    try:
        query = (
            select(Book).where(Book.id == book_id)
        )
        result = await session.execute(query)
        book = result.scalars().first()
        books_arr = book.to_dict() 
        return (
            JSONResponse(content=books_arr)
        )

    except Exception as e:
            print(f"An error occurred: {e}")
            raise HTTPException(status_code=500, detail=f"An error occurred: {e}")


@router.post("/api/add-favourite") 
async def add(user: User = Depends(get_current_user), book_id: int = Form(...), session: AsyncSession = Depends(get_session)): 
    user_id = user.id
    query = ( 
        insert(Favourite) 
        .values(user_id=user_id, book_id=book_id) 
        .returning(Favourite)
    ) 
 
    result = await session.execute(query)
    await session.commit()
    favourite = result.scalars().first()
    return favourite




@router.post("/api/delete-favourite")
async def delete_book(user: User = Depends(get_current_user), book_id: int = Form(...), session: AsyncSession = Depends(get_session)):
    try:
        # Используя оператор AND из SQLAlchemy
        query = delete(Favourite).where(
            and_(Favourite.user_id == user.id, Favourite.book_id == book_id)
        )
        

        # Выполняем запрос
        await session.execute(query)
        await session.commit()

        return {"message": "Книга успешно удалена из избранных."}

    except Exception as e:
        print(f"An error occurred: {e}")
        raise HTTPException(status_code=500, detail=f"An error occurred: {e}")

