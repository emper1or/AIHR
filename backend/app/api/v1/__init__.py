"""API v1 router."""
from fastapi import APIRouter

from app.api.v1 import auth, users, vacancies, candidates, pipeline, matching, tasks

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(vacancies.router, prefix="/vacancies", tags=["vacancies"])
api_router.include_router(candidates.router, prefix="/candidates", tags=["candidates"])
api_router.include_router(pipeline.router, prefix="/pipeline", tags=["pipeline"])
api_router.include_router(matching.router, tags=["matching"])
api_router.include_router(tasks.router, prefix="/tasks", tags=["tasks"])

