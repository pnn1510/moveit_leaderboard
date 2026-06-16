from fastapi import APIRouter

from moveit_leaderboard.api.routes import leaderboard

api_router = APIRouter()
api_router.include_router(leaderboard.router)
