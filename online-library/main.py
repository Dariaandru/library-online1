from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.main_router import router


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Фронтенд React
    allow_credentials=True,
    allow_methods=["*"],      # Разрешить все HTTP-методы (GET, POST и др.)
    allow_headers=["*"],     # Разрешить все заголовки
)

app.include_router(router)
