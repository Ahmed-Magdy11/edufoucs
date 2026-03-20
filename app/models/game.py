from datetime import datetime, timezone
from typing import Optional, List, Dict, Any
from beanie import Document
from pydantic import BaseModel, Field
from pymongo import IndexModel, ASCENDING, DESCENDING


class GameLevelData(BaseModel):
    level: int
    data: Dict[str, Any] = {}

class Game(Document):
    title: str
    category: Optional[str] = None
    levels: List[GameLevelData] = []
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Settings:
        name = "games"
        indexes = [
        IndexModel([("category", ASCENDING)], name="ix_game_category"),
        IndexModel([("title", ASCENDING)], name="ix_game_title"),
    ]

