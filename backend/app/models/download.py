"""Download management models."""

from datetime import datetime
from typing import List, Optional

from sqlalchemy import Boolean, DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base


class Download(Base):
    """Download model for managing media downloads."""

    __tablename__ = "downloads"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    profile_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("profiles.id"), nullable=True
    )
    movie_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("movies.id"), nullable=True
    )
    tv_show_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("tv_shows.id"), nullable=True
    )
    title: Mapped[str] = mapped_column(String(300), nullable=False)
    media_type: Mapped[str] = mapped_column(String(20), nullable=False)  # "movie" or "tv_show"
    quality: Mapped[str] = mapped_column(String(50), default="1080p")
    status: Mapped[str] = mapped_column(String(50), default="pending")  # pending, downloading, completed, failed, paused
    progress: Mapped[float] = mapped_column(Float, default=0.0)
    size_bytes: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    downloaded_bytes: Mapped[int] = mapped_column(Integer, default=0)
    download_url: Mapped[Optional[str]] = mapped_column(String(1000), nullable=True)
    save_path: Mapped[Optional[str]] = mapped_column(String(1000), nullable=True)
    error_message: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    started_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    completed_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    # Relationships
    user: Mapped["User"] = relationship("User", back_populates="download_history")
    profile: Mapped[Optional["Profile"]] = relationship(
        "Profile", back_populates="downloads"
    )
    movie: Mapped[Optional["Movie"]] = relationship("Movie", back_populates="downloads")
    tv_show: Mapped[Optional["TVShow"]] = relationship("TVShow", back_populates="downloads")


class Activity(Base):
    """Activity log model for tracking user actions and system events."""

    __tablename__ = "activities"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id: Mapped[Optional[int]] = mapped_column(ForeignKey("users.id"), nullable=True)
    profile_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("profiles.id"), nullable=True
    )
    action: Mapped[str] = mapped_column(String(100), nullable=False)
    entity_type: Mapped[str] = mapped_column(String(50), nullable=False)
    entity_id: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    activity_metadata: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, index=True)


class WatchProgress(Base):
    """Watch progress model for tracking continue watching."""

    __tablename__ = "watch_progress"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    profile_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("profiles.id"), nullable=True
    )
    movie_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("movies.id"), nullable=True
    )
    tv_show_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("tv_shows.id"), nullable=True
    )
    season_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("tv_seasons.id"), nullable=True
    )
    episode_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("tv_episodes.id"), nullable=True
    )
    position_seconds: Mapped[int] = mapped_column(default=0)
    duration_seconds: Mapped[int] = mapped_column(default=0)
    completed: Mapped[bool] = mapped_column(Boolean, default=False)
    last_watched: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # Relationships
    user: Mapped["User"] = relationship("User", back_populates="watch_progress")
    profile: Mapped[Optional["Profile"]] = relationship(
        "Profile", back_populates="watch_progress"
    )
    movie: Mapped[Optional["Movie"]] = relationship("Movie", back_populates="watch_progress")
    tv_show: Mapped[Optional["TVShow"]] = relationship("TVShow", back_populates="watch_progress")


class WatchlistItem(Base):
    """Watchlist item model."""

    __tablename__ = "watchlist_items"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    profile_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("profiles.id"), nullable=True
    )
    movie_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("movies.id"), nullable=True
    )
    tv_show_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("tv_shows.id"), nullable=True
    )
    added_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # Relationships
    user: Mapped["User"] = relationship("User", back_populates="watchlist_items")
    profile: Mapped[Optional["Profile"]] = relationship(
        "Profile", back_populates="watchlist_items"
    )
    movie: Mapped[Optional["Movie"]] = relationship("Movie", back_populates="watchlist_items")
    tv_show: Mapped[Optional["TVShow"]] = relationship("TVShow", back_populates="watchlist_items")


class TorrentClient(Base):
    """Torrent client configuration model."""

    __tablename__ = "torrent_clients"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    client_type: Mapped[str] = mapped_column(String(50), nullable=False)  # "qbittorrent" or "transmission"
    host: Mapped[str] = mapped_column(String(255), nullable=False)
    port: Mapped[int] = mapped_column(nullable=False)
    username: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    password: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    base_path: Mapped[str] = mapped_column(String(255), default="")
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )


class TrackedMedia(Base):
    """Media items users want to track for torrent availability."""

    __tablename__ = "tracked_media"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    profile_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("profiles.id"), nullable=True
    )
    title: Mapped[str] = mapped_column(String(300), nullable=False)
    media_type: Mapped[str] = mapped_column(String(20), nullable=False)  # "movie" or "tv_show"
    imdb_id: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    tmdb_id: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    quality: Mapped[str] = mapped_column(String(50), default="1080p")
    status: Mapped[str] = mapped_column(String(50), default="tracking")  # tracking, found, downloading, completed, not_found
    magnet_uri: Mapped[Optional[str]] = mapped_column(String(1000), nullable=True)
    torrent_url: Mapped[Optional[str]] = mapped_column(String(1000), nullable=True)
    download_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("downloads.id"), nullable=True
    )
    last_checked: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    # Relationships
    user: Mapped["User"] = relationship("User", back_populates="tracked_media")
    profile: Mapped[Optional["Profile"]] = relationship(
        "Profile", back_populates="tracked_media"
    )
    download: Mapped[Optional["Download"]] = relationship("Download")