"""Download management routes."""

import os
from typing import Annotated, List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
from fastapi.responses import FileResponse, StreamingResponse
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc

from app.core.dependencies import get_db, get_current_user
from app.core.config import settings
from app.models.download import Download
from app.models.user import User
from app.schemas.download import DownloadResponse, DownloadCreate, DownloadUpdate

router = APIRouter()


@router.get("/", response_model=List[DownloadResponse])
async def get_downloads(
    current_user: Annotated[User, Depends(get_current_user)],
    db: AsyncSession = Depends(get_db),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    status_filter: Optional[str] = Query(None, alias="status"),
):
    """Get user's download history."""
    query = select(Download).where(Download.user_id == current_user.id)

    if status_filter:
        query = query.where(Download.status == status_filter)

    query = query.order_by(desc(Download.created_at)).offset(skip).limit(limit)
    result = await db.execute(query)
    downloads = result.scalars().all()
    return downloads


@router.post("/", response_model=DownloadResponse, status_code=status.HTTP_201_CREATED)
async def create_download(
    download_data: DownloadCreate,
    current_user: Annotated[User, Depends(get_current_user)],
    db: AsyncSession = Depends(get_db),
):
    """Create a new download entry."""
    download = Download(
        user_id=current_user.id,
        **download_data.model_dump(),
    )
    db.add(download)
    await db.commit()
    await db.refresh(download)
    return download


@router.get("/{download_id}", response_model=DownloadResponse)
async def get_download(
    download_id: int,
    current_user: Annotated[User, Depends(get_current_user)],
    db: AsyncSession = Depends(get_db),
):
    """Get a specific download by ID."""
    result = await db.execute(
        select(Download).where(
            Download.id == download_id, Download.user_id == current_user.id
        )
    )
    download = result.scalar_one_or_none()
    if not download:
        raise HTTPException(status_code=404, detail="Download not found")
    return download


@router.put("/{download_id}", response_model=DownloadResponse)
async def update_download(
    download_id: int,
    download_data: DownloadUpdate,
    current_user: Annotated[User, Depends(get_current_user)],
    db: AsyncSession = Depends(get_db),
):
    """Update a download's status/progress."""
    result = await db.execute(
        select(Download).where(
            Download.id == download_id, Download.user_id == current_user.id
        )
    )
    download = result.scalar_one_or_none()
    if not download:
        raise HTTPException(status_code=404, detail="Download not found")

    update_data = download_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(download, field, value)

    await db.commit()
    await db.refresh(download)
    return download


@router.delete("/{download_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_download(
    download_id: int,
    current_user: Annotated[User, Depends(get_current_user)],
    db: AsyncSession = Depends(get_db),
):
    """Delete a download record."""
    result = await db.execute(
        select(Download).where(
            Download.id == download_id, Download.user_id == current_user.id
        )
    )
    download = result.scalar_one_or_none()
    if not download:
        raise HTTPException(status_code=404, detail="Download not found")

    await db.delete(download)
    await db.commit()


@router.get("/{download_id}/stream")
async def stream_download(
    download_id: int,
    current_user: Annotated[User, Depends(get_current_user)],
    db: AsyncSession = Depends(get_db),
):
    """Stream a completed download file for playback."""
    result = await db.execute(
        select(Download).where(
            Download.id == download_id, Download.user_id == current_user.id
        )
    )
    download = result.scalar_one_or_none()
    if not download:
        raise HTTPException(status_code=404, detail="Download not found")

    if download.status != "completed":
        raise HTTPException(
            status_code=400,
            detail=f"Download not ready. Status: {download.status}",
        )

    save_path = download.save_path
    if not save_path or not os.path.exists(save_path):
        raise HTTPException(status_code=404, detail="Download file not found on disk")

    # Determine media type
    ext = os.path.splitext(save_path)[1].lower()
    media_type_map = {
        ".mp4": "video/mp4",
        ".mkv": "video/x-matroska",
        ".avi": "video/x-msvideo",
        ".webm": "video/webm",
        ".mov": "video/quicktime",
    }
    media_type = media_type_map.get(ext, "application/octet-stream")

    return FileResponse(
        path=save_path,
        media_type=media_type,
        filename=os.path.basename(save_path),
    )