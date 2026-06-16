from fastapi import APIRouter
from fastapi import BackgroundTasks
import pandas as pd
import asyncio

from moveit_leaderboard.models import Cache
from moveit_leaderboard.core.config import config
from moveit_leaderboard.core.const import TIMEZONE
from moveit_leaderboard.services.leaderboard import build_leaderboard


REFRESH_INTERVAL_SECONDS = config.refresh_data_interval


cache = Cache()
refresh_lock = asyncio.Lock()


async def refresh_cache(force: bool = False):
    """Refresh the in-memory cache. Skips if a refresh is already in progress,
    unless force=True is passed (force still waits for the lock, it just
    doesn't bail out early)."""
    if cache.is_refreshing and not force:
        return

    async with refresh_lock:
        cache.is_refreshing = True
        try:
            new_df = await asyncio.to_thread(build_leaderboard)
            cache.df = new_df
            cache.last_updated = pd.Timestamp.now(TIMEZONE)
        except Exception as e:
            print(f"[refresh_cache] Error refreshing leaderboard: {e}")
        finally:
            cache.is_refreshing = False


async def refresh_cache_loop():
    while True:
        await refresh_cache()
        await asyncio.sleep(REFRESH_INTERVAL_SECONDS)


router = APIRouter(prefix="/leaderboard")


@router.get("/")
def get_leaderboard():
    # Pass 'is_refreshing' so the frontend can show a loader if needed
    if cache.df is None:
        return {"data": [], "last_updated": None, "is_refreshing": cache.is_refreshing}
    return {
        "data": cache.df.to_dict(orient="records"),
        "last_updated": cache.last_updated.isoformat(timespec="seconds")
        if cache.last_updated
        else None,
        "is_refreshing": cache.is_refreshing,
    }


@router.post("/refresh")
async def trigger_refresh(background_tasks: BackgroundTasks):
    """Manually trigger a leaderboard refresh in the background.
    Returns immediately with the currently cached data while the
    refresh runs asynchronously."""
    background_tasks.add_task(refresh_cache, True)
    return {
        "message": "Leaderboard refresh scheduled",
        "last_updated": cache.last_updated.isoformat() if cache.last_updated else None,
        "is_refreshing": True,
        "data": cache.df.to_dict(orient="records") if cache.df is not None else [],
    }
