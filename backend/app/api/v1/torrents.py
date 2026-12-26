"""Torrent download management routes."""

from typing import Annotated, Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc

from app.core.dependencies import get_db, get_current_user
from app.models.download import TorrentClient
from app.models.user import User
from app.schemas.user import (
    TorrentClientCreate,
    TorrentClientResponse,
    TorrentClientUpdate,
    TorrentTestResponse,
    TorrentAddRequest,
)
from app.services.torrent_download_service import torrent_service

router = APIRouter(tags=["torrents"])


# --- Torrent Client Configuration ---


@router.get("/client", response_model=Optional[TorrentClientResponse])
async def get_torrent_client(
    db: AsyncSession = Depends(get_db),
    current_user: Annotated[User, Depends(get_current_user)] = None,
):
    """Get the configured torrent client."""
    result = await db.execute(
        select(TorrentClient).where(TorrentClient.is_active == True)  # noqa: E712
    )
    client = result.scalar_one_or_none()
    return client


@router.post("/client", response_model=TorrentClientResponse, status_code=status.HTTP_201_CREATED)
async def create_torrent_client(
    client_data: TorrentClientCreate,
    db: AsyncSession = Depends(get_db),
    current_user: Annotated[User, Depends(get_current_user)] = None,
):
    """Configure a torrent client (qBittorrent or Transmission)."""
    # Deactivate existing clients
    await db.execute(
        select(TorrentClient)  # placeholder to ensure no active clients remain
    )
    from sqlalchemy import update

    await db.execute(update(TorrentClient).where(TorrentClient.is_active == True).values(is_active=False))  # noqa: E712

    client = TorrentClient(**client_data.model_dump())
    db.add(client)
    await db.commit()
    await db.refresh(client)

    # Update the global torrent service
    from app.services.torrent_client import TorrentClientConfig

    config = TorrentClientConfig(
        client_type=client.client_type,
        host=client.host,
        port=client.port,
        username=client.username,
        password=client.password,
        base_path=client.base_path,
    )
    torrent_service.configure(config)

    return client


@router.put("/client/{client_id}", response_model=TorrentClientResponse)
async def update_torrent_client(
    client_id: int,
    client_data: TorrentClientUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: Annotated[User, Depends(get_current_user)] = None,
):
    """Update torrent client configuration."""
    result = await db.execute(select(TorrentClient).where(TorrentClient.id == client_id))
    client = result.scalar_one_or_none()
    if not client:
        raise HTTPException(status_code=404, detail="Torrent client not found")

    update_data = client_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(client, field, value)

    await db.commit()
    await db.refresh(client)

    # Reconfigure the service
    from app.services.torrent_client import TorrentClientConfig

    config = TorrentClientConfig(
        client_type=client.client_type,
        host=client.host,
        port=client.port,
        username=client.username,
        password=client.password,
        base_path=client.base_path,
    )
    torrent_service.configure(config)

    return client


@router.delete("/client/{client_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_torrent_client(
    client_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: Annotated[User, Depends(get_current_user)] = None,
):
    """Delete a torrent client configuration."""
    result = await db.execute(select(TorrentClient).where(TorrentClient.id == client_id))
    client = result.scalar_one_or_none()
    if not client:
        raise HTTPException(status_code=404, detail="Torrent client not found")

    await db.delete(client)
    await db.commit()

    # Reset the service
    torrent_service._client = None
    torrent_service._config = None


# --- Torrent Operations ---


@router.get("/test", response_model=TorrentTestResponse)
async def test_torrent_connection():
    """Test the configured torrent client connection."""
    return await torrent_service.test_connection()


@router.post("/add", response_model=dict, status_code=status.HTTP_201_CREATED)
async def add_torrent_download(
    request: TorrentAddRequest,
    db: AsyncSession = Depends(get_db),
    current_user: Annotated[User, Depends(get_current_user)] = None,
):
    """Add a new torrent download via magnet link or torrent URL."""
    if not torrent_service.is_configured():
        raise HTTPException(
            status_code=400,
            detail="No torrent client configured. Go to Settings > Downloads to configure qBittorrent or Transmission first.",
        )

    try:
        download = await torrent_service.add_torrent(
            magnet_uri=request.magnet_uri,
            torrent_url=request.torrent_url,
            title=request.title,
            media_type=request.media_type,
            quality=request.quality,
            save_path=request.save_path,
            user_id=current_user.id,
        )
        return {
            "id": download.id,
            "title": download.title,
            "status": download.status,
            "progress": download.progress,
            "message": "Torrent added successfully",
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/downloads", response_model=list[dict])
async def list_torrent_downloads(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
    current_user: Annotated[User, Depends(get_current_user)] = None,
):
    """List all torrent downloads from the database."""
    from app.models.download import Download

    result = await db.execute(
        select(Download)
        .where(Download.user_id == current_user.id)
        .order_by(desc(Download.created_at))
        .offset(skip)
        .limit(limit)
    )
    downloads = result.scalars().all()

    # Sync with torrent client if configured
    if torrent_service.is_configured():
        try:
            await torrent_service.sync_downloads()
        except Exception:
            pass  # Don't fail the request if sync fails

    return [
        {
            "id": d.id,
            "title": d.title,
            "media_type": d.media_type,
            "quality": d.quality,
            "status": d.status,
            "progress": d.progress,
            "size_bytes": d.size_bytes,
            "downloaded_bytes": d.downloaded_bytes,
            "save_path": d.save_path,
            "download_url": d.download_url,
            "error_message": d.error_message,
            "started_at": d.started_at,
            "completed_at": d.completed_at,
            "created_at": d.created_at,
        }
        for d in downloads
    ]


@router.post("/sync")
async def sync_torrents():
    """Manually sync torrent client state with the database."""
    if not torrent_service.is_configured():
        raise HTTPException(
            status_code=400, detail="No torrent client configured"
        )
    await torrent_service.sync_downloads()
    return {"message": "Torrents synced successfully"}


@router.delete("/{download_id}", status_code=status.HTTP_204_NO_CONTENT)
async def remove_torrent_download(
    download_id: int,
    delete_files: bool = Query(False),
    db: AsyncSession = Depends(get_db),
    current_user: Annotated[User, Depends(get_current_user)] = None,
):
    """Remove a torrent download from client and database."""
    success = await torrent_service.remove_download(
        download_id, current_user.id, delete_files
    )
    if not success:
        raise HTTPException(status_code=404, detail="Download not found")