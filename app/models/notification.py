from datetime import datetime, timezone
from beanie import Document
from pydantic import Field
from pymongo import IndexModel, ASCENDING, DESCENDING


# Stores notifications for each user
class Notification(Document):
    user_id: str                   
    title: str                     
    body: str                     
    read: bool = False            
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))  # UTC timestamp

    class Settings:
        name = "notifications"
        indexes = [
            # Allows fast queries for a user's notifications, unread first, newest first
            IndexModel(
                [("user_id", ASCENDING), ("read", ASCENDING), ("created_at", DESCENDING)],
                name="ix_notif_user_read_created"
            ),
        ]