from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, create_async_engine, async_sessionmaker


from app.settings.settings import settings


async def get_engine() -> AsyncEngine:
    return create_async_engine(str(settings.db_url))


async def get_session():
    async_session = async_sessionmaker(
        await get_engine(), class_=AsyncSession, expire_on_commit=False
    )
    async with async_session() as session:
        try:
            yield session
        finally:
            await session.close()
