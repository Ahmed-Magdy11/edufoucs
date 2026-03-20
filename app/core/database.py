from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie

from app.core.config import settings

from app.models.user import User
from app.models.child_profile import ChildProfile
from app.models.course import Course
from app.models.lesson import Lesson
from app.models.enrollment import Enrollment
from app.models.progress import ProgressEntry, ProgressLog, UserStats
from app.models.game import Game
from app.models.quiz import Quiz
from app.models.reward import Reward, UserReward
from app.models.notification import Notification
from app.models.eye_tracking import EyeTrackingSession
from app.models.transaction import Transaction
from app.models.accessibility import AccessibilityProfile

client: AsyncIOMotorClient | None = None

async def init_db() -> None:
    global client
    client = AsyncIOMotorClient(settings.MONGODB_URL)
    db = client[settings.DATABASE_NAME]
    await init_beanie(
        database=db,
        document_models=[
            User, ChildProfile, Course, Lesson, Enrollment,
            ProgressEntry, ProgressLog, UserStats,
            Game, Quiz,
            Reward, UserReward,
            Notification,
            EyeTrackingSession,
            Transaction,
            AccessibilityProfile,
        ],
    )

async def close_db() -> None:
    global client
    if client is not None:
        client.close()
        client = None
