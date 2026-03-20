from fastapi import APIRouter

from app.api.v1.endpoints import auth, children, courses, lessons, games, quizzes, progress, rewards, notifications, eye_tracking, admin

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(auth.router, prefix="/auth", tags=["Auth"])
api_router.include_router(children.router, prefix="/children", tags=["Children"])
api_router.include_router(courses.router, prefix="/courses", tags=["Courses"])
api_router.include_router(lessons.router, prefix="/lessons", tags=["Lessons"])
api_router.include_router(games.router, prefix="/games", tags=["Games"])
api_router.include_router(quizzes.router, prefix="/quizzes", tags=["Quizzes"])
api_router.include_router(progress.router, prefix="/progress", tags=["Progress"])
api_router.include_router(rewards.router, prefix="/rewards", tags=["Rewards"])
api_router.include_router(notifications.router, prefix="/notifications", tags=["Notifications"])
api_router.include_router(eye_tracking.router, prefix="/eye-tracking", tags=["Eye Tracking"])
api_router.include_router(admin.router, prefix="/admin", tags=["Admin"])
