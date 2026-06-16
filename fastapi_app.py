from fastapi import FastAPI

from moveit_leaderboard.install import playwright_install

from moveit_leaderboard.core.config import config
from moveit_leaderboard.api.main import api_router

playwright_install()

REFRESH_INTERVAL_SECONDS = config.refresh_data_interval


app = FastAPI()

app.include_router(api_router)
