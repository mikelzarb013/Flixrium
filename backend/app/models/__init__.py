"""Database models package."""
# Import all models to ensure they are registered with SQLAlchemy
# Order matters to avoid circular reference issues
from app.db.database import Base  # noqa: F401
from app.models.user import User, Profile, UserSettings  # noqa: F401
from app.models.media import (
    Movie,
    Genre,
    MovieGenre,
    TVShow,
    TVSeason,
    TVEpisode,
    TVShowGenre,
    Collection,
    CollectionItem,
)  # noqa: F401
from app.models.download import Download, Activity, WatchProgress, WatchlistItem, TorrentClient, TrackedMedia  # noqa: F401