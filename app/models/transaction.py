from datetime import datetime, timezone
from typing import Optional
from beanie import Document
from pydantic import Field
from pymongo import IndexModel, ASCENDING, DESCENDING

class Transaction(Document):
    user_id: str
    amount: float
    status: str = "pending"  # pending|paid|failed
    start_date: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    end_date: Optional[datetime] = None

    class Settings:
        name = "transactions"
        indexes = [
        IndexModel([("user_id", ASCENDING), ("status", ASCENDING), ("start_date", DESCENDING)], name="ix_tx_user_status_start"),
    ]

