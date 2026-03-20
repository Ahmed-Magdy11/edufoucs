from datetime import datetime, timezone
from typing import Optional
from beanie import Document
from pydantic import Field
from pymongo import IndexModel, ASCENDING, DESCENDING


class AccessibilityProfile(Document):
    user_id: str
    sensitivity: float = 0.5
    dwell_time: float = 1.5
    eye_config: Optional[str] = "default"
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Settings:
        name = "accessibility_profiles"
        indexes = [
        IndexModel([("user_id", ASCENDING)], name="ix_accessibility_user_id", unique=True),]

