"""Media library models for movies, TV shows, and collections."""

from datetime import datetime
from typing import List, Optional

from sqlalchemy import Boolean, DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.dialects.sqlite import JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base


class Movie(Base):
    """Movie model for the media library."""

    __tablename__ = "movies"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(300), nullable=False, index=True)
    original_title: Mapped[Optional[str]] = mapped_column(String(300), nullable=True)
    tagline: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    overview: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    release_date: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True, index=True)
    runtime: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    vote_average: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    vote_count: Mapped[int] = mapped_column(default=0)
    popularity: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    poster_path: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    backdrop_path: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    imdb_id: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    tmdb_id: Mapped[Optional[int]] = mapped_column(Integer, nullable=True, unique=True)
    adult: Mapped[bool] = mapped_column(Boolean, default=False)
    is_demo: Mapped[bool] = mapped_column(Boolean, default=False)
    torrent_info: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    # Relationships
    genres: Mapped[List["MovieGenre"]] = relationship(
        "MovieGenre", back_populates="movie", cascade="all, delete-orphan"
    )
    watch_progress: Mapped[List["WatchProgress"]] = relationship(
        "WatchProgress", back_populates="movie", cascade="all, delete-orphan"
    )
    watchlist_items: Mapped[List["WatchlistItem"]] = relationship(
        "WatchlistItem", back_populates="movie", cascade="all, delete-orphan"
    )
    downloads: Mapped[List["Download"]] = relationship(
        "Download", back_populates="movie", cascade="all, delete-orphan"
    )


class Genre(Base):
    """Genre model for categorizing media."""

    __tablename__ = "genres"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)
    slug: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)

    movies: Mapped[List["MovieGenre"]] = relationship(
        "MovieGenre", back_populates="genre", cascade="all, delete-orphan"
    )
    tv_shows: Mapped[List["TVShowGenre"]] = relationship(
        "TVShowGenre", back_populates="genre", cascade="all, delete-orphan"
    )


class MovieGenre(Base):
    """Association table for movies and genres."""

    __tablename__ = "movie_genres"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    movie_id: Mapped[int] = mapped_column(ForeignKey("movies.id"), nullable=False)
    genre_id: Mapped[int] = mapped_column(ForeignKey("genres.id"), nullable=False)

    movie: Mapped["Movie"] = relationship("Movie", back_populates="genres")
    genre: Mapped["Genre"] = relationship("Genre", back_populates="movies")


class TVShow(Base):
    """TV Show model for the media library."""

    __tablename__ = "tv_shows"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(300), nullable=False, index=True)
    original_title: Mapped[Optional[str]] = mapped_column(String(300), nullable=True)
    tagline: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    overview: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    first_air_date: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True, index=True)
    last_air_date: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    number_of_seasons: Mapped[int] = mapped_column(default=0)
    number_of_episodes: Mapped[int] = mapped_column(default=0)
    episode_runtime: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    vote_average: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    vote_count: Mapped[int] = mapped_column(default=0)
    popularity: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    poster_path: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    backdrop_path: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    imdb_id: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    tmdb_id: Mapped[Optional[int]] = mapped_column(Integer, nullable=True, unique=True)
    adult: Mapped[bool] = mapped_column(Boolean, default=False)
    is_demo: Mapped[bool] = mapped_column(Boolean, default=False)
    torrent_info: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    # Relationships
    seasons: Mapped[List["TVSeason"]] = relationship(
        "TVSeason", back_populates="tv_show", cascade="all, delete-orphan"
    )
    genres: Mapped[List["TVShowGenre"]] = relationship(
        "TVShowGenre", back_populates="tv_show", cascade="all, delete-orphan"
    )
    watch_progress: Mapped[List["WatchProgress"]] = relationship(
        "WatchProgress", back_populates="tv_show", cascade="all, delete-orphan"
    )
    watchlist_items: Mapped[List["WatchlistItem"]] = relationship(
        "WatchlistItem", back_populates="tv_show", cascade="all, delete-orphan"
    )
    downloads: Mapped[List["Download"]] = relationship(
        "Download", back_populates="tv_show", cascade="all, delete-orphan"
    )


class TVSeason(Base):
    """TV Season model."""

    __tablename__ = "tv_seasons"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    tv_show_id: Mapped[int] = mapped_column(ForeignKey("tv_shows.id"), nullable=False)
    season_number: Mapped[int] = mapped_column(Integer, nullable=False)
    title: Mapped[Optional[str]] = mapped_column(String(300), nullable=True)
    overview: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    air_date: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    poster_path: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    episode_count: Mapped[int] = mapped_column(default=0)
    is_demo: Mapped[bool] = mapped_column(Boolean, default=False)

    tv_show: Mapped["TVShow"] = relationship("TVShow", back_populates="seasons")

    episodes: Mapped[List["TVEpisode"]] = relationship(
        "TVEpisode", back_populates="season", cascade="all, delete-orphan"
    )


class TVEpisode(Base):
    """TV Episode model."""

    __tablename__ = "tv_episodes"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    season_id: Mapped[int] = mapped_column(ForeignKey("tv_seasons.id"), nullable=False)
    episode_number: Mapped[int] = mapped_column(Integer, nullable=False)
    title: Mapped[str] = mapped_column(String(300), nullable=False)
    overview: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    air_date: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    runtime: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    vote_average: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    still_path: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    is_demo: Mapped[bool] = mapped_column(Boolean, default=False)

    season: Mapped["TVSeason"] = relationship("TVSeason", back_populates="episodes")


class TVShowGenre(Base):
    """Association table for TV shows and genres."""

    __tablename__ = "tv_show_genres"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    tv_show_id: Mapped[int] = mapped_column(ForeignKey("tv_shows.id"), nullable=False)
    genre_id: Mapped[int] = mapped_column(ForeignKey("genres.id"), nullable=False)

    tv_show: Mapped["TVShow"] = relationship("TVShow", back_populates="genres")
    genre: Mapped["Genre"] = relationship("Genre", back_populates="tv_shows")


class Collection(Base):
    """Media collection model for grouping related content."""

    __tablename__ = "collections"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(300), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    poster_path: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    backdrop_path: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    is_demo: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # Relationships
    items: Mapped[List["CollectionItem"]] = relationship(
        "CollectionItem", back_populates="collection", cascade="all, delete-orphan"
    )


class CollectionItem(Base):
    """Association table for collections and media items."""

    __tablename__ = "collection_items"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    collection_id: Mapped[int] = mapped_column(ForeignKey("collections.id"), nullable=False)
    movie_id: Mapped[Optional[int]] = mapped_column(ForeignKey("movies.id"), nullable=True)
    tv_show_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("tv_shows.id"), nullable=True
    )
    item_type: Mapped[str] = mapped_column(String(20), nullable=False)  # "movie" or "tv_show"

    collection: Mapped["Collection"] = relationship("Collection", back_populates="items")
    movie: Mapped[Optional["Movie"]] = relationship("Movie")
    tv_show: Mapped[Optional["TVShow"]] = relationship("TVShow")