from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase

from core.config import settings

async_engine = create_async_engine(
    url = settings.get_db
)

session_factory = async_sessionmaker(async_engine, expire_on_commit=False, class_=AsyncSession)

async def get_session():
    async with session_factory() as session:
        yield session

SessionDep = Annotated[AsyncSession, Depends(get_session)]

class Base(DeclarativeBase):
    def __repr__(self):
        cols = []
        for col in self.__table__.columns:
            cols.append(col.name)

        return f"<{self.__class__.__name__}({', '.join(cols)})>"
