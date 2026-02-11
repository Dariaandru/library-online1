from functools import lru_cache
from pydantic_settings import BaseSettings

class Settings(BaseSettings):

    POSTGRES_HOST: str
    POSTGRES_PORT: int
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str

    JWT_ACCESS_LIFETIME_MINUTES: int
    JWT_REFRESH_LIFETIME_DAYS: int
    JWT_SECRET_KEY: str

    class Config:
        env_file = ".env"

    @property
    def db_url(self):
        # driver://user:pass@localhost/dbname
        return f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"

def get_settings() -> Settings:
    return Settings()

settings: Settings = get_settings()