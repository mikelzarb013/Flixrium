"""Database initialization with demo data."""

import asyncio
from datetime import datetime, timedelta

from sqlalchemy import select

from app.core.config import settings
from app.db.database import async_session_maker, engine
from app.models.download import Activity, Download, WatchProgress
from app.models.media import (
    Collection,
    CollectionItem,
    Genre,
    Movie,
    MovieGenre,
    TVEpisode,
    TVSeason,
    TVShow,
    TVShowGenre,
)
from app.models.user import Profile, User, UserSettings
from app.db.database import Base


DEMO_MOVIES = [
    {
        "title": "The Midnight Garden",
        "original_title": "The Midnight Garden",
        "tagline": "Some secrets bloom only at night.",
        "overview": "A cinematic journey through a hidden garden that holds the key to a forgotten past. When a reclusive botanist discovers a mysterious garden that only appears at midnight, she uncovers secrets that will change everything.",
        "release_date": datetime(2024, 3, 15),
        "runtime": 128,
        "vote_average": 8.4,
        "vote_count": 1247,
        "popularity": 95.6,
        "poster_path": "/demo/posters/midnight-garden.jpg",
        "backdrop_path": "/demo/backdrops/midnight-garden.jpg",
        "imdb_id": "tt1234567",
        "tmdb_id": 1001,
        "genres": ["Drama", "Mystery"],
    },
    {
        "title": "Neon Horizon",
        "original_title": "Neon Horizon",
        "tagline": "The future is bright. And dangerous.",
        "overview": "In a city where neon lights never fade, a data courier stumbles upon a conspiracy that threatens to reshape society. With time running out, she must deliver the truth before it's erased forever.",
        "release_date": datetime(2024, 6, 22),
        "runtime": 142,
        "vote_average": 7.9,
        "vote_count": 3102,
        "popularity": 112.3,
        "poster_path": "/demo/posters/neon-horizon.jpg",
        "backdrop_path": "/demo/backdrops/neon-horizon.jpg",
        "imdb_id": "tt2345678",
        "tmdb_id": 1002,
        "genres": ["Sci-Fi", "Action", "Thriller"],
    },
    {
        "title": "Crimson Tide",
        "original_title": "Crimson Tide",
        "tagline": "Beneath the surface, nothing is as it seems.",
        "overview": "A naval commander faces a mutiny when conflicting orders arrive during a crisis at sea. As tensions rise aboard the submarine, the line between duty and morality blurs.",
        "release_date": datetime(2023, 11, 8),
        "runtime": 135,
        "vote_average": 8.1,
        "vote_count": 2843,
        "popularity": 88.9,
        "poster_path": "/demo/posters/crimson-tide.jpg",
        "backdrop_path": "/demo/backdrops/crimson-tide.jpg",
        "imdb_id": "tt3456789",
        "tmdb_id": 1003,
        "genres": ["Action", "Drama", "War"],
    },
    {
        "title": "Silent Echo",
        "original_title": "Silent Echo",
        "tagline": "Some memories never fade.",
        "overview": "A composer loses her hearing but discovers she can still create music through vibrations and memory. A poignant story about art, loss, and rediscovery.",
        "release_date": datetime(2024, 1, 12),
        "runtime": 118,
        "vote_average": 8.7,
        "vote_count": 1987,
        "popularity": 103.4,
        "poster_path": "/demo/posters/silent-echo.jpg",
        "backdrop_path": "/demo/backdrops/silent-echo.jpg",
        "imdb_id": "tt4567890",
        "tmdb_id": 1004,
        "genres": ["Drama", "Music"],
    },
    {
        "title": "Wild Frontier",
        "original_title": "Wild Frontier",
        "tagline": "The west was never won. It was survived.",
        "overview": "A former lawman returns to the town he left behind, only to find it under the grip of a ruthless outlaw gang. Justice demands he pick up his guns one last time.",
        "release_date": datetime(2023, 9, 30),
        "runtime": 151,
        "vote_average": 7.6,
        "vote_count": 1523,
        "popularity": 74.2,
        "poster_path": "/demo/posters/wild-frontier.jpg",
        "backdrop_path": "/demo/backdrops/wild-frontier.jpg",
        "imdb_id": "tt5678901",
        "tmdb_id": 1005,
        "genres": ["Western", "Action"],
    },
]


DEMO_TV_SHOWS = [
    {
        "title": "Stellar Command",
        "original_title": "Stellar Command",
        "tagline": "Beyond the stars lies duty.",
        "overview": "Follow the crew of the deep-space vessel Elysium as they explore uncharted systems, encounter alien civilizations, and defend humanity from threats beyond the rim.",
        "first_air_date": datetime(2023, 10, 5),
        "last_air_date": datetime(2024, 3, 18),
        "number_of_seasons": 2,
        "number_of_episodes": 18,
        "episode_runtime": "45",
        "vote_average": 8.5,
        "vote_count": 5642,
        "popularity": 124.8,
        "poster_path": "/demo/posters/stellar-command.jpg",
        "backdrop_path": "/demo/backdrops/stellar-command.jpg",
        "imdb_id": "tt6789012",
        "tmdb_id": 2001,
        "genres": ["Sci-Fi", "Drama", "Adventure"],
        "seasons": [
            {
                "season_number": 1,
                "title": "First Contact",
                "overview": "The Elysium embarks on its maiden voyage, making first contact with an unknown civilization.",
                "air_date": datetime(2023, 10, 5),
                "poster_path": "/demo/posters/stellar-command-s1.jpg",
                "episode_count": 10,
                "episodes": [
                    {
                        "episode_number": 1,
                        "title": "Launch",
                        "overview": "The crew assembles and the Elysium departs Earth orbit.",
                        "air_date": datetime(2023, 10, 5),
                        "runtime": 45,
                        "vote_average": 8.3,
                        "still_path": "/demo/stills/stellar-command-s1e1.jpg",
                    },
                    {
                        "episode_number": 2,
                        "title": "The Anomaly",
                        "overview": "A strange energy signature appears on long-range sensors.",
                        "air_date": datetime(2023, 10, 12),
                        "runtime": 44,
                        "vote_average": 8.1,
                        "still_path": "/demo/stills/stellar-command-s1e2.jpg",
                    },
                ],
            },
            {
                "season_number": 2,
                "title": "The Rim",
                "overview": "Venturing to the edge of known space, the crew faces their greatest challenge yet.",
                "air_date": datetime(2024, 1, 15),
                "poster_path": "/demo/posters/stellar-command-s2.jpg",
                "episode_count": 8,
                "episodes": [
                    {
                        "episode_number": 1,
                        "title": "Edge of Darkness",
                        "overview": "The crew reaches the edge of mapped space.",
                        "air_date": datetime(2024, 1, 15),
                        "runtime": 46,
                        "vote_average": 8.4,
                        "still_path": "/demo/stills/stellar-command-s2e1.jpg",
                    },
                ],
            },
        ],
    },
    {
        "title": "The Agency",
        "original_title": "The Agency",
        "tagline": "Trust no one. Not even yourself.",
        "overview": "Deep within a covert intelligence division, agents operate in the shadows to protect national security. When one agent discovers a mole within the agency, loyalties are tested and lives are at stake.",
        "first_air_date": datetime(2024, 2, 14),
        "last_air_date": datetime(2024, 5, 9),
        "number_of_seasons": 1,
        "number_of_episodes": 10,
        "episode_runtime": "52",
        "vote_average": 8.2,
        "vote_count": 3891,
        "popularity": 145.6,
        "poster_path": "/demo/posters/the-agency.jpg",
        "backdrop_path": "/demo/backdrops/the-agency.jpg",
        "imdb_id": "tt7890123",
        "tmdb_id": 2002,
        "genres": ["Thriller", "Drama", "Action"],
        "seasons": [
            {
                "season_number": 1,
                "title": "Infiltration",
                "overview": "The first season introduces the agency and its most dangerous operation yet.",
                "air_date": datetime(2024, 2, 14),
                "poster_path": "/demo/posters/the-agency-s1.jpg",
                "episode_count": 10,
                "episodes": [
                    {
                        "episode_number": 1,
                        "title": "Deep Cover",
                        "overview": "Agent Reid goes undercover to expose a traitor.",
                        "air_date": datetime(2024, 2, 14),
                        "runtime": 52,
                        "vote_average": 8.0,
                        "still_path": "/demo/stills/the-agency-s1e1.jpg",
                    },
                    {
                        "episode_number": 2,
                        "title": "Double Cross",
                        "overview": "Loyalties shift when a trusted ally reveals their true colors.",
                        "air_date": datetime(2024, 2, 21),
                        "runtime": 50,
                        "vote_average": 8.3,
                        "still_path": "/demo/stills/the-agency-s1e2.jpg",
                    },
                ],
            },
        ],
    },
    {
        "title": "Coastal Lives",
        "original_title": "Coastal Lives",
        "tagline": "The ocean connects us all.",
        "overview": "A drama series following the interconnected lives of residents in a small coastal town where everyone knows everyone's business—and everyone has secrets.",
        "first_air_date": datetime(2023, 4, 20),
        "last_air_date": datetime(2024, 6, 30),
        "number_of_seasons": 3,
        "number_of_episodes": 24,
        "episode_runtime": "48",
        "vote_average": 7.9,
        "vote_count": 2654,
        "popularity": 91.3,
        "poster_path": "/demo/posters/coastal-lives.jpg",
        "backdrop_path": "/demo/backdrops/coastal-lives.jpg",
        "imdb_id": "tt8901234",
        "tmdb_id": 2003,
        "genres": ["Drama", "Romance"],
        "seasons": [
            {
                "season_number": 1,
                "title": "New Beginnings",
                "overview": "Newcomers arrive in the coastal town, disrupting long-standing relationships.",
                "air_date": datetime(2023, 4, 20),
                "poster_path": "/demo/posters/coastal-lives-s1.jpg",
                "episode_count": 8,
                "episodes": [
                    {
                        "episode_number": 1,
                        "title": "Arrival",
                        "overview": "A mysterious stranger arrives in town.",
                        "air_date": datetime(2023, 4, 20),
                        "runtime": 48,
                        "vote_average": 7.8,
                        "still_path": "/demo/stills/coastal-lives-s1e1.jpg",
                    },
                ],
            },
        ],
    },
]


DEMO_GENRES = [
    "Action", "Adventure", "Animation", "Comedy", "Crime", "Documentary",
    "Drama", "Family", "Fantasy", "History", "Horror", "Music", "Mystery",
    "Romance", "Sci-Fi", "Thriller", "War", "Western",
]


DEMO_COLLECTIONS = [
    {
        "title": "Sci-Fi Essentials",
        "description": "Journey to the stars with the best science fiction cinema.",
        "poster_path": "/demo/collections/sci-fi-essentials.jpg",
        "movies": ["Neon Horizon", "Silent Echo"],
    },
    {
        "title": "Drama Collection",
        "description": "Powerful stories that move and inspire.",
        "poster_path": "/demo/collections/drama-collection.jpg",
        "movies": ["The Midnight Garden", "Crimson Tide"],
    },
]


DEMO_USER = {
    "email": "demo@flixrium.app",
    "username": "demo",
    "full_name": "Demo User",
    "password": "demo1234",
}


async def init_demo_data() -> None:
    """Initialize the database with demo data."""
    if not settings.DEMO_DATA_ENABLED:
        return

    async with async_session_maker() as session:
        # Check if data already exists
        result = await session.execute(select(User).limit(1))
        if result.scalar_one_or_none():
            return  # Data already seeded

        # Create demo user
        from app.core.security import get_password_hash

        user = User(
            email=DEMO_USER["email"],
            username=DEMO_USER["username"],
            full_name=DEMO_USER["full_name"],
            hashed_password=get_password_hash(DEMO_USER["password"]),
            is_active=True,
            is_verified=True,
        )
        session.add(user)
        await session.flush()

        # Create default profile
        profile = Profile(
            user_id=user.id,
            name="Demo",
            avatar_color="#007AFF",
            is_default=True,
        )
        session.add(profile)
        await session.flush()

        # Create user settings
        settings_obj = UserSettings(
            user_id=user.id,
            theme="dark",
            language="en",
            auto_play_next=True,
            playback_quality="auto",
            max_concurrent_downloads=3,
        )
        session.add(settings_obj)

        # Create genres
        genre_objs = {}
        for genre_name in DEMO_GENRES:
            genre = Genre(name=genre_name, slug=genre_name.lower().replace(" ", "-"))
            session.add(genre)
            await session.flush()
            genre_objs[genre_name] = genre

        # Create movies
        movie_objs = {}
        for movie_data in DEMO_MOVIES:
            movie_genres = movie_data.pop("genres")
            movie = Movie(**movie_data, is_demo=True)
            session.add(movie)
            await session.flush()
            movie_objs[movie_data["title"]] = movie

            for genre_name in movie_genres:
                mg = MovieGenre(movie_id=movie.id, genre_id=genre_objs[genre_name].id)
                session.add(mg)

        # Create TV shows
        tv_show_objs = {}
        for show_data in DEMO_TV_SHOWS:
            show_genres = show_data.pop("genres")
            seasons_data = show_data.pop("seasons")
            show = TVShow(**show_data, is_demo=True)
            session.add(show)
            await session.flush()
            tv_show_objs[show_data["title"]] = show

            for genre_name in show_genres:
                tsg = TVShowGenre(tv_show_id=show.id, genre_id=genre_objs[genre_name].id)
                session.add(tsg)

            for season_data in seasons_data:
                episodes_data = season_data.pop("episodes")
                season = TVSeason(
                    tv_show_id=show.id,
                    is_demo=True,
                    **season_data,
                )
                session.add(season)
                await session.flush()

                for ep_data in episodes_data:
                    episode = TVEpisode(
                        season_id=season.id,
                        is_demo=True,
                        **ep_data,
                    )
                    session.add(episode)

        # Create collections
        for collection_data in DEMO_COLLECTIONS:
            collection_movies = collection_data.pop("movies")
            collection = Collection(**collection_data, is_demo=True)
            session.add(collection)
            await session.flush()

            for movie_title in collection_movies:
                movie = movie_objs[movie_title]
                ci = CollectionItem(
                    collection_id=collection.id,
                    movie_id=movie.id,
                    item_type="movie",
                )
                session.add(ci)

        # Create some watch progress
        midnight_garden = movie_objs["The Midnight Garden"]
        watch = WatchProgress(
            user_id=user.id,
            profile_id=profile.id,
            movie_id=midnight_garden.id,
            position_seconds=1245,
            duration_seconds=7680,
            completed=False,
            last_watched=datetime.utcnow() - timedelta(days=2),
        )
        session.add(watch)

        # Create some downloads
        neon_horizon = movie_objs["Neon Horizon"]
        download = Download(
            user_id=user.id,
            profile_id=profile.id,
            movie_id=neon_horizon.id,
            title="Neon Horizon",
            media_type="movie",
            quality="1080p",
            status="completed",
            progress=100.0,
            size_bytes=4500000000,
            downloaded_bytes=4500000000,
            save_path="/downloads/Neon.Horizon.2024.1080p.mkv",
            completed_at=datetime.utcnow() - timedelta(days=1),
        )
        session.add(download)

        # Create activity
        activity = Activity(
            user_id=user.id,
            profile_id=profile.id,
            action="watch",
            entity_type="movie",
            entity_id=midnight_garden.id,
            description="Watched The Midnight Garden",
            activity_metadata=None,
        )
        session.add(activity)

        await session.commit()
        print("Demo data initialized successfully!")


async def init_db() -> None:
    """Initialize database and tables."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    await init_demo_data()


if __name__ == "__main__":
    asyncio.run(init_db())