"""Tracked media routes for torrent monitoring."""

from typing import Annotated, List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc

from app.core.dependencies import get_db, get_current_user
from app.models.download import TrackedMedia
from app.models.user import User
from app.schemas.download import (
    TrackedMediaResponse,
    TrackedMediaCreate,
)

router = APIRouter(prefix="/tracked-media", tags=["tracked-media"])


@router.get("/", response_model=List[TrackedMediaResponse])
async def get_tracked_media(
    current_user: Annotated[User, Depends(get_current_user)],
    db: AsyncSession = Depends(get_db),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    status: Optional[str] = Query(None),
):
    """Get user's tracked media items."""
    query = select(TrackedMedia).where(TrackedMedia.user_id == current_user.id)

    if status:
        query = query.where(TrackedMedia.status == status)

    query = query.order_by(desc(TrackedMedia.created_at)).offset(skip).limit(limit)
    result = await db.execute(query)
    items = result.scalars().all()
    return items


@router.post("/", response_model=TrackedMediaResponse, status_code=status.HTTP_201_CREATED)
async def add_tracked_media(
    media_data: TrackedMediaCreate,
    current_user: Annotated[User, Depends(get_current_user)],
    db: AsyncSession = Depends(get_db),
):
    """Add a media item to track for torrent availability."""
    # Check if already tracked
    result = await db.execute(
        select(TrackedMedia).where(
            TrackedMedia.user_id == current_user.id,
            TrackedMedia.title == media_data.title,
            TrackedMedia.media_type == media_data.media_type,
        )
    )
    existing = result.scalar_one_or_none()
    if existing:
        raise HTTPException(
            status_code=400,
            detail=f"{media_data.title} is already being tracked",
        )

    tracked = TrackedMedia(
        user_id=current_user.id,
        title=media_data.title,
        media_type=media_data.media_type,
        imdb_id=media_data.imdb_id,
        tmdb_id=media_data.tmdb_id,
        quality=media_data.quality,
        status="tracking",
    )
    db.add(tracked)
    await db.commit()
    await db.refresh(tracked)
    return tracked


@router.get("/{tracked_id}", response_model=TrackedMediaResponse)
async def get_tracked_media_item(
    tracked_id: int,
    current_user: Annotated[User, Depends(get_current_user)],
    db: AsyncSession = Depends(get_db),
):
    """Get a specific tracked media item."""
    result = await db.execute(
        select(TrackedMedia).where(
            TrackedMedia.id == tracked_id, TrackedMedia.user_id == current_user.id
        )
    )
    item = result.scalar_one_or_none()
    if not item:
        raise HTTPException(status_code=404, detail="Tracked media not found")
    return item


@router.put("/{tracked_id}", response_model=TrackedMediaResponse)
async def update_tracked_media(
    tracked_id: int,
    media_data: TrackedMediaCreate,
    current_user: Annotated[User, Depends(get_current_user)],
    db: AsyncSession = Depends(get_db),
):
    """Update a tracked media item."""
    result = await db.execute(
        select(TrackedMedia).where(
            TrackedMedia.id == tracked_id, TrackedMedia.user_id == current_user.id
        )
    )
    item = result.scalar_one_or_none()
    if not item:
        raise HTTPException(status_code=404, detail="Tracked media not found")

    update_data = media_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(item, field, value)

    await db.commit()
    await db.refresh(item)
    return item


@router.delete("/{tracked_id}", status_code=status.HTTP_204_NO_CONTENT)
async def remove_tracked_media(
    tracked_id: int,
    current_user: Annotated[User, Depends(get_current_user)],
    db: AsyncSession = Depends(get_db),
):
    """Remove a tracked media item."""
    result = await db.execute(
        select(TrackedMedia).where(
            TrackedMedia.id == tracked_id, TrackedMedia.user_id == current_user.id
        )
    )
    item = result.scalar_one_or_none()
    if not item:
        raise HTTPException(status_code=404, detail="Tracked media not found")

    await db.delete(item)
    await db.commit()