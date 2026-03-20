from datetime import datetime, timezone
from typing import Optional, List
from beanie import Document
from pydantic import BaseModel, Field
from pymongo import IndexModel, ASCENDING, DESCENDING

class LessonStep(BaseModel):
    title: str
    content: str

class Lesson(Document):
    course_id: str
    title: str
    subject: Optional[str] = None
    difficulty: Optional[str] = None
    steps: List[LessonStep] = []
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Settings:
        name = "lessons"
        indexes = [
        IndexModel([("course_id", ASCENDING)], name="ix_lesson_course_id"),
        IndexModel([("subject", ASCENDING)], name="ix_lesson_subject"),
        IndexModel([("difficulty", ASCENDING)], name="ix_lesson_difficulty"),
    ]

