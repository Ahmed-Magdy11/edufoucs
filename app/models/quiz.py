from datetime import datetime, timezone
from typing import Optional, List
from beanie import Document
from pydantic import BaseModel, Field
from pymongo import IndexModel, ASCENDING, DESCENDING

class QuizQuestion(BaseModel):
    question: str
    choices: List[str]
    correct_index: int

class Quiz(Document):
    title: str
    lesson_id: Optional[str] = None
    questions: List[QuizQuestion] = []
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Settings:
        name = "quizzes"
        indexes = [
        IndexModel([("lesson_id", ASCENDING)], name="ix_quiz_lesson_id"),
        IndexModel([("title", ASCENDING)], name="ix_quiz_title"),
    ]

