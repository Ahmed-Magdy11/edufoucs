from datetime import datetime, timezone
from typing import Optional
from beanie import Document
from pydantic import Field
from pymongo import IndexModel, ASCENDING, DESCENDING


# Records user activity for lessons, games, quizzes
class ProgressEntry(Document):
    user_id: str
    kind: str  # lesson | game | quiz
    ref_id: str
    attention_score: Optional[int] = None
    completed_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Settings:
        name = "progress_entries"
        indexes = [
            IndexModel(
                [("user_id", ASCENDING), ("completed_at", DESCENDING)],
                name="ix_progress_user_completed"
            ),
            IndexModel(
                [("user_id", ASCENDING), ("kind", ASCENDING), ("ref_id", ASCENDING)],
                name="ix_progress_user_kind_ref"
            ),
        ]



# Simplified version for lesson logs only
class ProgressLog(Document):
    user_id: str
    lesson_id: str
    attention_score: Optional[int] = None
    completed_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Settings:
        name = "progress_logs"
        indexes = [
            # Search by user and latest completed first
            IndexModel([("user_id", ASCENDING), ("completed_at", DESCENDING)], name="ix_prog_user_completed"),
            # Search by user and lesson
            IndexModel([("user_id", ASCENDING), ("lesson_id", ASCENDING)], name="ix_prog_user_lesson"),
        ]




# Stores aggregated stats for each user
class UserStats(Document):
    user_id: str
    lessons_completed: int = 0
    games_completed: int = 0
    quizzes_completed: int = 0
    total_points: int = 0
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Settings:
        name = "user_stats"
        indexes = [
            IndexModel([("user_id", ASCENDING)], unique=True, name="uq_stats_user"),
        ]