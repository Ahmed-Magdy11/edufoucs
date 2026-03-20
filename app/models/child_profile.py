from datetime import datetime, timezone
from typing import Optional
from beanie import Document
from pydantic import Field
from pymongo import IndexModel, ASCENDING, DESCENDING


class ChildProfile(Document):
    parent_id: str
    name: str
    age: Optional[int] = None
    disability: Optional[str] = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Settings:
        name = "child_profiles"
        indexes = [
        IndexModel([("parent_id", ASCENDING)], name="ix_child_parent_id"),
    ]

