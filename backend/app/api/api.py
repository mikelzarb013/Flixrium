"""Main API router that includes all route modules."""

from fastapi import APIRouter

from app.api.v1 import auth, users, media, downloads, activity, settings, watchlist, watch_progress, torrents, tracked_media

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["authentication"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(media.router, prefix="/media", tags=["media"])
api_router.include_router(downloads.router, prefix="/downloads", tags=["downloads"])
api_router.include_router(activity.router, prefix="/activity", tags=["activity"])
api_router.include_router(settings.router, prefix="/settings", tags=["settings"])
api_router.include_router(watchlist.router, prefix="/watchlist", tags=["watchlist"])
api_router.include_router(watch_progress.router, prefix="/watch-progress", tags=["watch-progress"])
api_router.include_router(torrents.router, prefix="/torrents", tags=["torrents"])
api_router.include_router(tracked_media.router, prefix="/tracked-media", tags=["tracked-media"])