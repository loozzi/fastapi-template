# src/db/setup.py
from collections.abc import AsyncGenerator
from typing import Optional
import os
from sqlalchemy import text
from src.utils import logger

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.pool import NullPool

from src.models import Base
from src.db import SQLAlchemyUserDatabase, BaseUserDatabase, ID
from src.models import User


# Database configuration
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+asyncpg://username:password@localhost:5432/dbname"
)

# Create async engine
engine = create_async_engine(
    DATABASE_URL,
    echo=False,  # Set to True for SQL logging in development
    poolclass=NullPool,  # Use NullPool for better async performance
    pool_pre_ping=True,  # Verify connections before use
)

# Create async session maker
async_session_maker = async_sessionmaker(
    engine, 
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
    autocommit=False
)


async def create_db_and_tables():
    """Create database tables."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def drop_db_and_tables():
    """Drop all database tables. Use with caution!"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
    """Dependency to get async database session."""
    async with async_session_maker() as session:
        try:
            yield session
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()


async def get_user_db(session: AsyncSession = Depends(get_async_session)) -> SQLAlchemyUserDatabase:
    logger.info("############ In the get_user_db function ")
    """Dependency to get user database instance."""
    return SQLAlchemyUserDatabase(session)


async def init_db():
    """Initialize database - create tables if they don't exist."""
    try:
        await create_db_and_tables()
        print("Database tables created successfully")
    except Exception as e:
        print(f"Error creating database tables: {e}")
        raise


async def close_db():
    """Close database connections."""
    await engine.dispose()


# Health check function
async def check_db_health() -> bool:
    """Check if database is accessible."""
    try:
        async with async_session_maker() as session:
            await session.execute(text("SELECT 1"))
            return True
    except Exception as e:
        print(f"Database health check failed: {e}")
        return False