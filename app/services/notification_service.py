from typing import Optional
from app.models.notification import Notification
from app.models.user import User

async def create_notification(user_id: str, title: str, body: str) -> Notification:
    notif = Notification(user_id=user_id, title=title, body=body)
    await notif.insert()
    # Push to Firebase could be added here if credentials are configured.
    return notif

async def notify_user(user: User, title: str, body: str) -> None:
    await create_notification(str(user.id), title, body)
