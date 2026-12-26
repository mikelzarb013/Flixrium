"""Media library routes for movies, TV shows, and collections."""

from typing import Annotated, List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, or_
from sqlalchemy.orm import selectinload

from app.core.dependencies import get_db, get_current_user
from app.models.media import (
    Movie, TVShow, TVSeason, TVEpisode, Genre, Collection, CollectionItem,
    MovieGenre, TVShowGenre,
)
from app.schemas.media import (
    MovieResponse, TVShowResponse, GenreResponse, CollectionResponse,
    SearchResult, TVSeasonResponse, TVEpisodeResponse, GenreBase,
)

router = APIRouter()


def _map_movie_response(movie: Movie) -> MovieResponse:
    """Convert a Movie model to MovieResponse schema with proper genre mapping."""
    return MovieResponse(
        id=movie.id,
        title=movie.title,
        original_title=movie.original_title,
        tagline=movie.tagline,
        overview=movie.overview,
        release_date=movie.release_date,
        runtime=movie.runtime,
        vote_average=movie.vote_average,
        vote_count=movie.vote_count,
        popularity=movie.popularity,
        poster_path=movie.poster_path,
        backdrop_path=movie.backdrop_path,
        imdb_id=movie.imdb_id,
        tmdb_id=movie.tmdb_id,
        adult=movie.adult,
        is_demo=movie.is_demo,
        torrent_info=movie.torrent_info,
        created_at=movie.created_at,
        updated_at=movie.updated_at,
        genres=[
            GenreResponse(id=mg.genre.id, name=mg.genre.name, slug=mg.genre.slug)
            for mg in movie.genres
        ],
    )


def _map_tv_show_response(show: TVShow) -> TVShowResponse:
    """Convert a TVShow model to TVShowResponse schema with proper genre mapping."""
    return TVShowResponse(
        id=show.id,
        title=show.title,
        original_title=show.original_title,
        tagline=show.tagline,
        overview=show.overview,
        first_air_date=show.first_air_date,
        last_air_date=show.last_air_date,
        number_of_seasons=show.number_of_seasons,
        number_of_episodes=show.number_of_episodes,
        episode_runtime=show.episode_runtime,
        vote_average=show.vote_average,
        vote_count=show.vote_count,
        popularity=show.popularity,
        poster_path=show.poster_path,
        backdrop_path=show.backdrop_path,
        imdb_id=show.imdb_id,
        tmdb_id=show.tmdb_id,
        adult=show.adult,
        is_demo=show.is_demo,
        torrent_info=show.torrent_info,
        created_at=show.created_at,
        updated_at=show.updated_at,
        genres=[
            GenreResponse(id=tg.genre.id, name=tg.genre.name, slug=tg.genre.slug)
            for tg in show.genres
        ],
    )


@router.get("/movies", response_model=List[MovieResponse])
async def get_movies(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    genre: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
):
    """Get a list of movies with optional genre filtering."""
    query = select(Movie).options(selectinload(Movie.genres).selectinload(MovieGenre.genre))

    if genre:
        query = query.join(MovieGenre).join(Genre).where(Genre.slug == genre)

    query = query.offset(skip).limit(limit)
    result = await db.execute(query)
    movies = result.scalars().all()
    return [_map_movie_response(m) for m in movies]


@router.get("/movies/{movie_id}", response_model=MovieResponse)
async def get_movie(
    movie_id: int,
    db: AsyncSession = Depends(get_db),
):
    """Get a single movie by ID."""
    result = await db.execute(
        select(Movie)
        .options(selectinload(Movie.genres).selectinload(MovieGenre.genre))
        .where(Movie.id == movie_id)
    )
    movie = result.scalar_one_or_none()
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")
    return _map_movie_response(movie)


@router.get("/tv-shows", response_model=List[TVShowResponse])
async def get_tv_shows(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    genre: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
):
    """Get a list of TV shows with optional genre filtering."""
    query = select(TVShow).options(selectinload(TVShow.genres).selectinload(TVShowGenre.genre))

    if genre:
        query = query.join(TVShowGenre).join(Genre).where(Genre.slug == genre)

    query = query.offset(skip).limit(limit)
    result = await db.execute(query)
    shows = result.scalars().all()
    return [_map_tv_show_response(s) for s in shows]


@router.get("/tv-shows/{tv_show_id}", response_model=TVShowResponse)
async def get_tv_show(
    tv_show_id: int,
    db: AsyncSession = Depends(get_db),
):
    """Get a single TV show by ID."""
    result = await db.execute(
        select(TVShow)
        .options(selectinload(TVShow.genres).selectinload(TVShowGenre.genre))
        .where(TVShow.id == tv_show_id)
    )
    show = result.scalar_one_or_none()
    if not show:
        raise HTTPException(status_code=404, detail="TV show not found")
    return _map_tv_show_response(show)


@router.get("/tv-shows/{tv_show_id}/seasons", response_model=List[TVSeasonResponse])
async def get_tv_show_seasons(
    tv_show_id: int,
    db: AsyncSession = Depends(get_db),
):
    """Get all seasons for a TV show."""
    result = await db.execute(
        select(TVSeason).where(TVSeason.tv_show_id == tv_show_id).order_by(TVSeason.season_number)
    )
    seasons = result.scalars().all()
    return seasons


@router.get("/seasons/{season_id}/episodes", response_model=List[TVEpisodeResponse])
async def get_season_episodes(
    season_id: int,
    db: AsyncSession = Depends(get_db),
):
    """Get all episodes for a season."""
    result = await db.execute(
        select(TVEpisode).where(TVEpisode.season_id == season_id).order_by(TVEpisode.episode_number)
    )
    episodes = result.scalars().all()
    return episodes


@router.get("/genres", response_model=List[GenreResponse])
async def get_genres(db: AsyncSession = Depends(get_db)):
    """Get all available genres."""
    result = await db.execute(select(Genre))
    genres = result.scalars().all()
    return genres


@router.get("/collections", response_model=List[CollectionResponse])
async def get_collections(db: AsyncSession = Depends(get_db)):
    """Get all media collections."""
    result = await db.execute(select(Collection))
    collections = result.scalars().all()
    return collections


@router.get("/collections/{collection_id}", response_model=CollectionResponse)
async def get_collection(
    collection_id: int,
    db: AsyncSession = Depends(get_db),
):
    """Get a single collection by ID."""
    result = await db.execute(select(Collection).where(Collection.id == collection_id))
    collection = result.scalar_one_or_none()
    if not collection:
        raise HTTPException(status_code=404, detail="Collection not found")
    return collection


@router.get("/search", response_model=SearchResult)
async def search_media(
    q: str = Query(..., min_length=1),
    db: AsyncSession = Depends(get_db),
):
    """Search across movies, TV shows, and collections."""
    search_pattern = f"%{q}%"

    # Search movies
    movie_result = await db.execute(
        select(Movie)
        .options(selectinload(Movie.genres).selectinload(MovieGenre.genre))
        .where(Movie.title.ilike(search_pattern))
        .limit(10)
    )
    movies = movie_result.scalars().all()

    # Search TV shows
    show_result = await db.execute(
        select(TVShow)
        .options(selectinload(TVShow.genres).selectinload(TVShowGenre.genre))
        .where(TVShow.title.ilike(search_pattern))
        .limit(10)
    )
    shows = show_result.scalars().all()

    # Search collections
    collection_result = await db.execute(
        select(Collection).where(Collection.title.ilike(search_pattern)).limit(10)
    )
    collections = collection_result.scalars().all()

    return SearchResult(
        movies=[_map_movie_response(m) for m in movies],
        tv_shows=[_map_tv_show_response(s) for s in shows],
        collections=collections,
    )