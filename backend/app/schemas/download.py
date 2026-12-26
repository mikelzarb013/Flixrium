"""Pydantic schemas for downloads and activity."""

from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel


class DownloadBase(BaseModel):
    title: str
    media_type: str
    quality: str = "1080p"
    download_url: Optional[str] = None


class DownloadCreate(DownloadBase):
    movie_id: Optional[int] = None
    tv_show_id: Optional[int] = None


class DownloadUpdate(BaseModel):
    status: Optional[str] = None
    progress: Optional[float] = None
    error_message: Optional[str] = None


class DownloadResponse(DownloadBase):
    id: int
    user_id: int
    profile_id: Optional[int] = None
    movie_id: Optional[int] = None
    tv_show_id: Optional[int] = None
    status: str
    progress: float
    size_bytes: Optional[int] = None
    downloaded_bytes: int
    save_path: Optional[str] = None
    error_message: Optional[str] = None
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class ActivityBase(BaseModel):
    action: str
    entity_type: str
    entity_id: Optional[int] = None
    description: Optional[str] = None


class ActivityResponse(ActivityBase):
    id: int
    user_id: Optional[int] = None
    profile_id: Optional[int] = None
    created_at: datetime

    class Config:
        from_attributes = True


# Watch progress
class WatchProgressBase(BaseModel):
    position_seconds: int = 0
    duration_seconds: int = 0
    completed: bool = False


class WatchProgressResponse(WatchProgressBase):
    id: int
    user_id: int
    profile_id: Optional[int] = None
    movie_id: Optional[int] = None
    tv_show_id: Optional[int] = None
    season_id: Optional[int] = None
    episode_id: Optional[int] = None
    last_watched: datetime

    class Config:
        from_attributes = True


# Watchlist
class WatchlistItemBase(BaseModel):
    movie_id: Optional[int] = None
    tv_show_id: Optional[int] = None


class WatchlistItemResponse(WatchlistItemBase):
    id: int
    user_id: int
    profile_id: Optional[int] = None
    added_at: datetime

    class Config:
        from_attributes = True


# Tracked Media (for torrent monitoring)
class TrackedMediaBase(BaseModel):
    title: str
    media_type: str  # "movie" or "tv_show"
    imdb_id: Optional[str] = None
    tmdb_id: Optional[int] = None
    quality: str = "1080p"


class TrackedMediaCreate(TrackedMediaBase):
    pass


class TrackedMediaResponse(TrackedMediaBase):
    id: int
    user_id: int
    profile_id: Optional[int] = None
    status: str
    magnet_uri: Optional[str] = None
    torrent_url: Optional[str] = None
    download_id: Optional[int] = None
    last_checked: Optional[datetime] = None
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True