from fastapi import APIRouter, Depends, HTTPException
from app.api.v1.deps import get_current_user
from app.models.notification import Notification
from app.schemas.schemas import NotificationOut, MessageOut
from app.models.user import User

router = APIRouter()

@router.get("/", response_model=list[NotificationOut])
async def my_notifications(user: User = Depends(get_current_user)):
    docs = await Notification.find(Notification.user_id == str(user.id)).sort(-Notification.created_at).to_list()
    return [NotificationOut(id=str(d.id), user_id=d.user_id, title=d.title, body=d.body, read=d.read, created_at=d.created_at) for d in docs]

@router.get("/unread-count")
async def unread_count(user: User = Depends(get_current_user)):
    count = await Notification.find(Notification.user_id == str(user.id), Notification.read == False).count()
    return {"unread": count}

@router.post("/{notif_id}/read", response_model=MessageOut)
async def mark_read(notif_id: str, user: User = Depends(get_current_user)):
    doc = await Notification.get(notif_id)
    if not doc or doc.user_id != str(user.id):
        raise HTTPException(404, "Not found")
    doc.read = True
    await doc.save()
    return MessageOut(message="Marked as read")

@router.post("/read-all", response_model=MessageOut)
async def read_all(user: User = Depends(get_current_user)):
    docs = await Notification.find(Notification.user_id == str(user.id), Notification.read == False).to_list()
    for d in docs:
        d.read = True
        await d.save()
    return MessageOut(message="Marked all as read")
