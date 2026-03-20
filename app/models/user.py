from beanie import Document
from pymongo import IndexModel, ASCENDING

class User(Document):
    name: str
    email: str
    password: str
    role: str
    parent_id: str | None = None

    class Settings:
        name = "users"
        indexes = [
            IndexModel([("email", ASCENDING)], unique=True, name="uq_users_email"),
        ]
