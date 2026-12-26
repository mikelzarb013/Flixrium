"""Pydantic schemas for media library items."""

from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel


# Genre schemas
class GenreBase(BaseModel):
    name: str


class GenreResponse(GenreBase):
    id: int
    slug: str

    class Config:
        from_attributes = True


# Movie schemas
class MovieBase(BaseModel):
    title: str
    original_title: Optional[str] = None
    tagline: Optional[str] = None
    overview: Optional[str] = None
    release_date: Optional[datetime] = None
    runtime: Optional[int] = None
    vote_average: Optional[float] = None
    vote_count: int = 0
    popularity: Optional[float] = None
    poster_path: Optional[str] = None
    backdrop_path: Optional[str] = None
    imdb_id: Optional[str] = None
    tmdb_id: Optional[int] = None
    adult: bool = False
    torrent_info: Optional[dict] = None


class MovieCreate(MovieBase):
    pass


class MovieResponse(MovieBase):
    id: int
    is_demo: bool
    created_at: datetime
    updated_at: Optional[datetime] = None
    genres: List[GenreResponse] = []

    class Config:
        from_attributes = True


# TV Show schemas
class TVShowBase(BaseModel):
    title: str
    original_title: Optional[str] = None
    tagline: Optional[str] = None
    overview: Optional[str] = None
    first_air_date: Optional[datetime] = None
    last_air_date: Optional[datetime] = None
    number_of_seasons: int = 0
    number_of_episodes: int = 0
    episode_runtime: Optional[str] = None
    vote_average: Optional[float] = None
    vote_count: int = 0
    popularity: Optional[float] = None
    poster_path: Optional[str] = None
    backdrop_path: Optional[str] = None
    imdb_id: Optional[str] = None
    tmdb_id: Optional[int] = None
    adult: bool = False
    torrent_info: Optional[dict] = None


class TVShowResponse(TVShowBase):
    id: int
    is_demo: bool
    created_at: datetime
    updated_at: Optional[datetime] = None
    genres: List[GenreResponse] = []

    class Config:
        from_attributes = True


# Season schemas
class TVSeasonBase(BaseModel):
    season_number: int
    title: Optional[str] = None
    overview: Optional[str] = None
    air_date: Optional[datetime] = None
    poster_path: Optional[str] = None
    episode_count: int = 0


class TVSeasonResponse(TVSeasonBase):
    id: int
    tv_show_id: int

    class Config:
        from_attributes = True


# Episode schemas
class TVEpisodeBase(BaseModel):
    episode_number: int
    title: str
    overview: Optional[str] = None
    air_date: Optional[datetime] = None
    runtime: Optional[int] = None
    vote_average: Optional[float] = None
    still_path: Optional[str] = None


class TVEpisodeResponse(TVEpisodeBase):
    id: int
    season_id: int

    class Config:
        from_attributes = True


# Collection schemas
class CollectionBase(BaseModel):
    title: str
    description: Optional[str] = None
    poster_path: Optional[str] = None
    backdrop_path: Optional[str] = None


class CollectionCreate(CollectionBase):
    pass


class CollectionResponse(CollectionBase):
    id: int
    is_demo: bool
    created_at: datetime

    class Config:
        from_attributes = True


# Search response
class SearchResult(BaseModel):
    movies: List[MovieResponse] = []
    tv_shows: List[TVShowResponse] = []
    collections: List[CollectionResponse] = []