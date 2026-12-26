"""User models for authentication and profiles."""

from datetime import datetime
from typing import List, Optional

from sqlalchemy import Boolean, DateTime, String, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base


class User(Base):
    """User account model."""

    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    username: Mapped[str] = mapped_column(String(100), unique=True, index=True, nullable=False)
    full_name: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    is_verified: Mapped[bool] = mapped_column(Boolean, default=False)
    avatar_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    # Relationships
    profiles: Mapped[List["Profile"]] = relationship(
        "Profile", back_populates="user", cascade="all, delete-orphan"
    )
    watchlist_items: Mapped[List["WatchlistItem"]] = relationship(
        "WatchlistItem", back_populates="user", cascade="all, delete-orphan"
    )
    download_history: Mapped[List["Download"]] = relationship(
        "Download", back_populates="user", cascade="all, delete-orphan"
    )
    watch_progress: Mapped[List["WatchProgress"]] = relationship(
        "WatchProgress", back_populates="user", cascade="all, delete-orphan"
    )
    tracked_media: Mapped[List["TrackedMedia"]] = relationship(
        "TrackedMedia", back_populates="user", cascade="all, delete-orphan"
    )


class Profile(Base):
    """User profile model for multi-user support."""

    __tablename__ = "profiles"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    avatar_color: Mapped[str] = mapped_column(String(20), default="#007AFF")
    is_kids_profile: Mapped[bool] = mapped_column(Boolean, default=False)
    is_default: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # Relationships
    user: Mapped["User"] = relationship("User", back_populates="profiles")
    watchlist_items: Mapped[List["WatchlistItem"]] = relationship(
        "WatchlistItem", back_populates="profile", cascade="all, delete-orphan"
    )
    watch_progress: Mapped[List["WatchProgress"]] = relationship(
        "WatchProgress", back_populates="profile", cascade="all, delete-orphan"
    )
    downloads: Mapped[List["Download"]] = relationship(
        "Download", back_populates="profile", cascade="all, delete-orphan"
    )
    tracked_media: Mapped[List["TrackedMedia"]] = relationship(
        "TrackedMedia", back_populates="profile", cascade="all, delete-orphan"
    )


class UserSettings(Base):
    """User preferences and settings."""

    __tablename__ = "user_settings"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), unique=True, nullable=False)
    theme: Mapped[str] = mapped_column(String(20), default="dark")
    language: Mapped[str] = mapped_column(String(10), default="en")
    auto_play_next: Mapped[bool] = mapped_column(Boolean, default=True)
    skip_intro: Mapped[bool] = mapped_column(Boolean, default=False)
    playback_quality: Mapped[str] = mapped_column(String(20), default="auto")
    subtitle_language: Mapped[str] = mapped_column(String(10), default="en")
    audio_language: Mapped[str] = mapped_column(String(10), default="original")
    notifications_enabled: Mapped[bool] = mapped_column(Boolean, default=True)
    download_location: Mapped[str] = mapped_column(String(500), default="./downloads")
    max_concurrent_downloads: Mapped[int] = mapped_column(default=3)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )