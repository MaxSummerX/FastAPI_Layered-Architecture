from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import AsyncSesioonLocal


async def get_async_db() -> AsyncGenerator[AsyncSession]:
    async with AsyncSesioonLocal() as db:
        yield db
