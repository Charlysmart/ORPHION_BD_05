from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine, AsyncSession
from sqlalchemy.orm import DeclarativeBase
from config.setting import Settings

setting = Settings()
DATABASEURL = setting.databaseurl

engine = create_async_engine(DATABASEURL, echo=True)

SessionLocal = async_sessionmaker(
    class_ = AsyncSession,
    bind=engine,
    expire_on_commit=False
)

class Base(DeclarativeBase):
    pass