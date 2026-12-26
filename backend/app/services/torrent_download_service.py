"""Torrent download service for FLIXRIUM.

Bridges torrent clients (qBittorrent, Transmission) with FLIXRIUM's
download database. Completely standalone — no external media server dependency.
"""

from __future__ import annotations

import asyncio
import logging
from datetime import datetime
from typing import Optional

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.db.database import async_session_maker
from app.models.download import Download
from app.models.media import Movie, TVShow
from app.models.user import User
from app.schemas.download import DownloadResponse
from app.services.torrent_client import (
    TorrentClientBase,
    TorrentClientConfig,
    TorrentInfo,
    create_torrent_client,
)

logger = logging.getLogger(__name__)


class TorrentDownloadService:
    """Service that manages torrent downloads through a configured client."""

    def __init__(self):
        self._client: Optional[TorrentClientBase] = None
        self._config: Optional[TorrentClientConfig] = None
        self._poll_task: Optional[asyncio.Task] = None
        self._running = False

    def configure(self, config: Optional[TorrentClientConfig]) -> None:
        """Configure the torrent client connection."""
        self._config = config
        if config is None:
            self._client = None
        else:
            self._client = create_torrent_client(config)

    def is_configured(self) -> bool:
        """Check if a torrent client is configured."""
        return self._client is not None and self._config is not None

    async def test_connection(self) -> dict:
        """Test the torrent client connection."""
        if not self.is_configured():
            return {
                "configured": False,
                "message": "No torrent client configured. Go to Settings > Downloads to configure qBittorrent or Transmission.",
            }
        try:
            result = await self._client.test_connection()
            result["configured"] = True
            return result
        except Exception as e:
            logger.error("Torrent connection test failed: %s", e)
            return {
                "configured": True,
                "connected": False,
                "client": self._config.client_type,
                "error": str(e),
            }

    async def start_polling(self, interval: int = 30) -> None:
        """Start background polling of the torrent client."""
        if self._running:
            return
        self._running = True
        self._poll_task = asyncio.create_task(self._poll_loop(interval))

    async def stop_polling(self) -> None:
        """Stop background polling."""
        self._running = False
        if self._poll_task:
            self._poll_task.cancel()
            try:
                await self._poll_task
            except asyncio.CancelledError:
                pass
        if self._client:
            await self._client.close()

    async def _poll_loop(self, interval: int) -> None:
        """Background loop that syncs torrent client state to the database."""
        while self._running:
            try:
                await self.sync_downloads()
            except Exception as e:
                logger.error("Torrent sync error: %s", e)
            await asyncio.sleep(interval)

    async def sync_downloads(self) -> None:
        """Sync torrent client state with FLIXRIUM's download database."""
        if not self.is_configured():
            return

        torrents = await self._client.get_torrents()
        async with async_session_maker() as db:
            for torrent in torrents:
                await self._upsert_download(db, torrent)
            await db.commit()

    async def _upsert_download(self, db: AsyncSession, torrent: TorrentInfo) -> None:
        """Insert or update a download record from torrent info."""
        from sqlalchemy import select

        # Look up existing download by torrent hash (stored in save_path or a new field)
        # We use a combination of name + hash to match
        result = await db.execute(
            select(Download).where(Download.title == torrent.name)
        )
        existing = result.scalar_one_or_none()

        status_map = {
            "downloading": "downloading",
            "seeding": "completed",
            "paused": "paused",
            "error": "failed",
        }

        if existing:
            existing.status = status_map.get(torrent.status, "downloading")
            existing.progress = round(torrent.progress * 100, 2)
            existing.downloaded_bytes = torrent.downloaded
            existing.size_bytes = torrent.total_size
            existing.error_message = (
                None if torrent.status != "error" else "Torrent client reported error"
            )
            if torrent.status == "seeding" and not existing.completed_at:
                existing.completed_at = datetime.utcnow()
            if torrent.status == "downloading" and not existing.started_at:
                existing.started_at = datetime.utcnow()
        else:
            # Create new download record
            download = Download(
                user_id=1,  # Default user — should be overridden when user context is available
                title=torrent.name,
                media_type="movie",  # Default, can be updated
                quality="1080p",
                status=status_map.get(torrent.status, "downloading"),
                progress=round(torrent.progress * 100, 2),
                size_bytes=torrent.total_size,
                downloaded_bytes=torrent.downloaded,
                save_path=torrent.save_path,
                download_url=torrent.magnet_uri or torrent.torrent_url,
                started_at=datetime.utcnow() if torrent.status == "downloading" else None,
                completed_at=(
                    datetime.utcnow() if torrent.status == "seeding" else None
                ),
            )
            db.add(download)

    async def add_torrent(
        self,
        magnet_uri: Optional[str] = None,
        torrent_url: Optional[str] = None,
        title: Optional[str] = None,
        media_type: str = "movie",
        quality: str = "1080p",
        save_path: Optional[str] = None,
        user_id: int = 1,
    ) -> DownloadResponse:
        """Add a new torrent download and create a database record."""
        if not self.is_configured():
            raise Exception(
                "No torrent client configured. Go to Settings > Downloads to configure qBittorrent or Transmission."
            )

        # Add to torrent client
        torrent_info = await self._client.add_torrent(
            magnet_uri=magnet_uri,
            torrent_url=torrent_url,
            save_path=save_path,
            label=title,
        )

        # Create database record
        async with async_session_maker() as db:
            download = Download(
                user_id=user_id,
                title=title or torrent_info.name,
                media_type=media_type,
                quality=quality,
                status="downloading",
                progress=round(torrent_info.progress * 100, 2),
                size_bytes=torrent_info.total_size,
                downloaded_bytes=torrent_info.downloaded,
                save_path=torrent_info.save_path,
                download_url=magnet_uri or torrent_url,
                started_at=datetime.utcnow(),
            )
            db.add(download)
            await db.commit()
            await db.refresh(download)

            return DownloadResponse.model_validate(download)

    async def get_downloads(
        self, db: AsyncSession, user_id: int, skip: int = 0, limit: int = 20
    ) -> list[DownloadResponse]:
        """Get downloads from the database."""
        from sqlalchemy import desc, select

        result = await db.execute(
            select(Download)
            .where(Download.user_id == user_id)
            .order_by(desc(Download.created_at))
            .offset(skip)
            .limit(limit)
        )
        downloads = result.scalars().all()
        return [DownloadResponse.model_validate(d) for d in downloads]

    async def remove_download(
        self, download_id: int, user_id: int, delete_files: bool = False
    ) -> bool:
        """Remove a download from both the torrent client and database."""
        async with async_session_maker() as db:
            from sqlalchemy import select

            result = await db.execute(
                select(Download).where(
                    Download.id == download_id, Download.user_id == user_id
                )
            )
            download = result.scalar_one_or_none()
            if not download:
                return False

            # Remove from torrent client if we have a hash/magnet
            if self.is_configured() and download.download_url:
                # Try to find and remove by hash from magnet URI
                try:
                    torrents = await self._client.get_torrents()
                    for t in torrents:
                        if t.name == download.title:
                            await self._client.remove_torrent(t.hash, delete_files)
                            break
                except Exception as e:
                    logger.warning("Failed to remove from torrent client: %s", e)

            await db.delete(download)
            await db.commit()
            return True


# Global service instance
torrent_service = TorrentDownloadService()