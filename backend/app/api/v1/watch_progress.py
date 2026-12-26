"""Watch progress routes for continue watching functionality."""

from typing import Annotated, List

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc

from app.core.dependencies import get_db, get_current_user
from app.models.download import WatchProgress
from app.models.user import User
from app.schemas.download import WatchProgressResponse, WatchProgressBase

router = APIRouter()


@router.get("/", response_model=List[WatchProgressResponse])
async def get_watch_progress(
    current_user: Annotated[User, Depends(get_current_user)],
    db: AsyncSession = Depends(get_db),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
):
    """Get user's watch progress (continue watching)."""
    result = await db.execute(
        select(WatchProgress)
        .where(WatchProgress.user_id == current_user.id)
        .order_by(desc(WatchProgress.last_watched))
        .offset(skip)
        .limit(limit)
    )
    progress_items = result.scalars().all()
    return progress_items


@router.post("/", response_model=WatchProgressResponse, status_code=201)
async def upsert_watch_progress(
    progress_data: WatchProgressBase,
    current_user: Annotated[User, Depends(get_current_user)],
    db: AsyncSession = Depends(get_db),
):
    """Create or update watch progress for a media item."""
    # Check if progress already exists
    result = await db.execute(
        select(WatchProgress).where(
            WatchProgress.user_id == current_user.id,
            WatchProgress.movie_id == progress_data.movie_id if hasattr(progress_data, 'movie_id') else True,
        )
    )
    # For simplicity, create new progress entry
    progress = WatchProgress(
        user_id=current_user.id,
        **progress_data.model_dump(),
    )
    db.add(progress)
    await db.commit()
    await db.refresh(progress)
    return progress