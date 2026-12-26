"""Test database operations."""

import pytest
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker

# Import all models to ensure they are registered with SQLAlchemy
# and forward references resolve correctly
from app.models import User, Profile, UserSettings  # noqa: F401
from app.models import Movie, Genre, MovieGenre  # noqa: F401
from app.models import Download, Activity, WatchProgress, WatchlistItem  # noqa: F401

from app.db.database import Base
from app.core.security import get_password_hash


TEST_DATABASE_URL = "sqlite+aiosqlite:///./test_flixrium.db"


@pytest.fixture
async def db_session():
    """Create an in-memory SQLite database session for testing."""
    engine = create_async_engine(TEST_DATABASE_URL, echo=False)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async_session = sessionmaker(
        engine, class_=AsyncSession, expire_on_commit=False
    )

    async with async_session() as session:
        yield session

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

    await engine.dispose()


@pytest.mark.asyncio
async def test_create_user(db_session: AsyncSession):
    """Test creating a user in the database."""
    user = User(
        email="test@example.com",
        username="testuser",
        full_name="Test User",
        hashed_password=get_password_hash("password123"),
        is_active=True,
        is_verified=False,
    )
    db_session.add(user)
    await db_session.commit()
    await db_session.refresh(user)

    assert user.id is not None
    assert user.username == "testuser"
    assert user.email == "test@example.com"


@pytest.mark.asyncio
async def test_create_movie_with_genre(db_session: AsyncSession):
    """Test creating a movie with genre."""
    genre = Genre(name="Drama", slug="drama")
    db_session.add(genre)
    await db_session.commit()
    await db_session.refresh(genre)

    movie = Movie(
        title="Test Movie",
        overview="A test movie",
        runtime=120,
        vote_average=8.5,
        is_demo=True,
    )
    db_session.add(movie)
    await db_session.commit()
    await db_session.refresh(movie)

    movie_genre = MovieGenre(movie_id=movie.id, genre_id=genre.id)
    db_session.add(movie_genre)
    await db_session.commit()

    # Verify
    assert movie.id is not None
    assert genre.id is not None
    assert movie.title == "Test Movie"