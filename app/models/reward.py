from datetime import datetime, timezone
from typing import Optional
from beanie import Document
from pydantic import Field
from pymongo import IndexModel, ASCENDING


# Stores all available rewards in the system
class Reward(Document):
    title: str
    description: Optional[str] = None
    required_points: int = 0
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Settings:
        name = "rewards"
        # Index to quickly find rewards by points needed
        indexes = [
            IndexModel([("required_points", ASCENDING)], name="required_points_1")
        ]



# Stores rewards granted to users
class UserReward(Document):
    user_id: str
    reward_id: str
    title: str
    seen: bool = False
    granted_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Settings:
        name = "user_rewards"
        indexes = [
            # Search by user, unseen/seen status, and reward
            IndexModel([("user_id", ASCENDING), ("seen", ASCENDING), ("reward_id", ASCENDING)],
                    name="ix_user_reward_user_seen_reward"),
            # Ensure each user gets each reward only once
            IndexModel([("user_id", ASCENDING), ("reward_id", ASCENDING)], unique=True,
                    name="uq_user_reward_user_reward"),
        ]