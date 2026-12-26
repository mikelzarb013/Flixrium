"""Pydantic schemas for user authentication and profiles."""

from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, EmailStr


# User schemas
class UserBase(BaseModel):
    email: EmailStr
    username: str
    full_name: Optional[str] = None


class UserCreate(UserBase):
    password: str


class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    avatar_url: Optional[str] = None


class UserResponse(UserBase):
    id: int
    is_active: bool
    is_verified: bool
    avatar_url: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


# Token schemas
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    user_id: Optional[int] = None


# Login
class LoginRequest(BaseModel):
    username: str
    password: str


# Profile schemas
class ProfileBase(BaseModel):
    name: str
    avatar_color: str = "#007AFF"
    is_kids_profile: bool = False
    is_default: bool = False


class ProfileCreate(ProfileBase):
    pass


class ProfileUpdate(BaseModel):
    name: Optional[str] = None
    avatar_color: Optional[str] = None
    is_kids_profile: Optional[bool] = None


class ProfileResponse(ProfileBase):
    id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True


# Settings schemas
class UserSettingsBase(BaseModel):
    theme: str = "dark"
    language: str = "en"
    auto_play_next: bool = True
    skip_intro: bool = False
    playback_quality: str = "auto"
    subtitle_language: str = "en"
    audio_language: str = "original"
    notifications_enabled: bool = True
    download_location: str = "./downloads"
    max_concurrent_downloads: int = 3


class UserSettingsUpdate(BaseModel):
    theme: Optional[str] = None
    language: Optional[str] = None
    auto_play_next: Optional[bool] = None
    skip_intro: Optional[bool] = None
    playback_quality: Optional[str] = None
    subtitle_language: Optional[str] = None
    audio_language: Optional[str] = None
    notifications_enabled: Optional[bool] = None
    download_location: Optional[str] = None
    max_concurrent_downloads: Optional[int] = None


class UserSettingsResponse(UserSettingsBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True