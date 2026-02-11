import datetime

from fastapi import HTTPException
import jwt
from app.settings.settings import settings
from enum import Enum

class JWTTokenType(Enum):
    ACCESS = "access"
    REFRESH = "refresh"


class JWTManager:
    def __init__(self):
        ...

    async def encode_token(
        self, payload: dict, token_type: JWTTokenType = JWTTokenType.ACCESS
    ) -> str:
        jwt_payload = payload.copy()

        expires = (
            datetime.datetime.now(tz=datetime.timezone.utc)
            + datetime.timedelta(minutes=settings.JWT_ACCESS_LIFETIME_MINUTES)
            if token_type == JWTTokenType.ACCESS
            else datetime.datetime.now(tz=datetime.timezone.utc)
            + datetime.timedelta(days=settings.JWT_REFRESH_LIFETIME_DAYS)
        )

        jwt_payload.update({"exp": expires})

        return jwt.encode(
            jwt_payload,
            settings.JWT_SECRET_KEY,
            algorithm="HS256",
        )

    async def decode_token(self, token: str) -> dict | None:
        try:
            return jwt.decode(
                token, settings.JWT_SECRET_KEY, algorithms=["HS256"]
            )
        except:
            raise HTTPException(status_code=401, detail="Invalid token")