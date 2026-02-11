from fastapi import APIRouter, Depends, Form
from app.database.connector import get_session
from app.database.models.models import User
from app.schema.access_token import AccessToken
from app.schema.user_register import UserRegister
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, insert, delete, update

from app.security.jwt_manager import JWTManager
router = APIRouter()

@router.post("/api/login") 
async def authorize(username: str = Form(...), password: str = Form(...), session: AsyncSession = Depends(get_session)): 
    query = ( 
        select(User) 
        .where(User.login == username, User.password == password) 
    ) 
 
    result = await session.execute(query) 
    user = result.scalars().first() 
    return AccessToken( 
        access_token=await JWTManager().encode_token({"user_id": user.id}) 
    )

@router.post("/api/register")
async def register(data: UserRegister, session: AsyncSession = Depends(get_session)):

    expression = (
        insert(User)
        .values(login=data.login, password=data.password, name=data.name)
        .returning(User)
    )

    result = await session.execute(expression)
    await session.commit()
    user = result.scalars().first()
    return user