from datetime import datetime, timezone
from typing import Optional, List, Dict, Any
from beanie import Document
from pydantic import Field
from pymongo import IndexModel, ASCENDING, DESCENDING


# Stores eye tracking session data for each user
class EyeTrackingSession(Document):
    user_id: str                                    
    started_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))  # Session start time
    ended_at: Optional[datetime] = None            # Session end time (optional)
    device: Optional[str] = None                   # Device used for tracking
    gaze_points: List[Dict[str, Any]] = []         

    class Settings:
        name = "eye_tracking_sessions"
        indexes = [
            # Search sessions by user, newest started first
            IndexModel([("user_id", ASCENDING), ("started_at", DESCENDING)], name="ix_eye_user_started"),
            # Search sessions by user, newest ended first
            IndexModel([("user_id", ASCENDING), ("ended_at", DESCENDING)], name="ix_eye_user_ended"),
        ]