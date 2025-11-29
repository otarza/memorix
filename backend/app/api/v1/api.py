from fastapi import APIRouter
from app.api.v1.endpoints import login, users, courses, units, study

api_router = APIRouter()
api_router.include_router(login.router, tags=["login"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(courses.router, prefix="/courses", tags=["courses"])
api_router.include_router(units.router, prefix="/units", tags=["units"])
api_router.include_router(study.router, prefix="/study", tags=["study"])
