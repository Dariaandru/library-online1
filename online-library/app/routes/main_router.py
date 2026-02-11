from fastapi import APIRouter
from app.routes.authorization_router import router as authorization_router
from app.routes.film_router import router as film_router

router = APIRouter()
router.include_router(authorization_router)
router.include_router(film_router)