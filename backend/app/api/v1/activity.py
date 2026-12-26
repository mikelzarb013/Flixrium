"""Activity feed routes."""

from typing import Annotated, List

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc

from app.core.dependencies import get_db, get_current_user
from app.models.download import Activity
from app.models.user import User
from app.schemas.download import ActivityResponse, ActivityBase

router = APIRouter()


@router.get("/", response_model=List[ActivityResponse])
async def get_activity(
    current_user: Annotated[User, Depends(get_current_user)],
    db: AsyncSession = Depends(get_db),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
):
    """Get user's activity feed."""
    result = await db.execute(
        select(Activity)
        .where(Activity.user_id == current_user.id)
        .order_by(desc(Activity.created_at))
        .offset(skip)
        .limit(limit)
    )
    activities = result.scalars().all()
    return activities


@router.post("/", response_model=ActivityResponse, status_code=201)
async def create_activity(
    activity_data: ActivityBase,
    current_user: Annotated[User, Depends(get_current_user)],
    db: AsyncSession = Depends(get_db),
):
    """Create a new activity entry."""
    activity = Activity(
        user_id=current_user.id,
        **activity_data.model_dump(),
    )
    db.add(activity)
    await db.commit()
    await db.refresh(activity)
    return activity