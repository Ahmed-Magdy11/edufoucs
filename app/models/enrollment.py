from datetime import datetime, timezone
from beanie import Document
from pydantic import Field
from pymongo import IndexModel, ASCENDING, DESCENDING

class Enrollment(Document):
    user_id: str
    course_id: str
    enrolled_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Settings:
        name = "enrollments"
        indexes = [
        IndexModel([("user_id", ASCENDING), ("course_id", ASCENDING)], unique=True, name="uq_enroll_user_course"),
    ]
