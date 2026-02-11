from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.connector import get_session
from app.database.models.models import User
from app.security.jwt_manager import JWTManager

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/login")


async def get_current_user(
    token: str = Depends(oauth2_scheme), session: AsyncSession = Depends(get_session)
):
    data = await JWTManager().decode_token(token)

    user_id = int(data["user_id"])

    query = (
        select(User)
        .where(User.id == user_id)
    )
    result = await session.execute(query)
    user = result.scalars().first()
    return user
