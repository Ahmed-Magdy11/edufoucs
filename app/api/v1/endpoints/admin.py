from fastapi import APIRouter, Depends, HTTPException
from app.api.v1.deps import require_roles
from app.models.user import User
from app.models.lesson import Lesson
from app.models.game import Game
from app.models.quiz import Quiz
from app.models.progress import ProgressEntry
from app.schemas.schemas import UserOut, AdminUserCreateIn, ToggleActiveOut, AnalyticsOut
from app.core.security import hash_password

router = APIRouter()

@router.get("/users", response_model=list[UserOut])
async def list_users(admin: User = Depends(require_roles(["admin"]))):
    docs = await User.find_all().to_list()
    return [
        UserOut(
            id=str(u.id), name=u.name, email=u.email, role=u.role,
            parent_id=u.parent_id, disability=u.disability, is_active=u.is_active, created_at=u.created_at
        )
        for u in docs
    ]

@router.post("/users", response_model=UserOut)
async def create_user(payload: AdminUserCreateIn, admin: User = Depends(require_roles(["admin"]))):
    existing = await User.find_one(User.email == payload.email)
    if existing:
        raise HTTPException(400, "Email already registered")
    u = User(
        name=payload.name,
        email=payload.email,
        password_hash=hash_password(payload.password),
        role=payload.role,
        disability=payload.disability,
        is_active=True,
    )
    await u.insert()
    return UserOut(id=str(u.id), name=u.name, email=u.email, role=u.role, parent_id=u.parent_id, disability=u.disability, is_active=u.is_active, created_at=u.created_at)

@router.put("/users/{user_id}/toggle-active", response_model=ToggleActiveOut)
async def toggle_active(user_id: str, admin: User = Depends(require_roles(["admin"]))):
    u = await User.get(user_id)
    if not u:
        raise HTTPException(404, "Not found")
    u.is_active = not u.is_active
    await u.save()
    return ToggleActiveOut(id=str(u.id), is_active=u.is_active)

@router.delete("/users/{user_id}")
async def delete_user(user_id: str, admin: User = Depends(require_roles(["admin"]))):
    u = await User.get(user_id)
    if not u:
        raise HTTPException(404, "Not found")
    await u.delete()
    return {"message": "deleted"}

@router.get("/analytics", response_model=AnalyticsOut)
async def analytics(admin: User = Depends(require_roles(["admin"]))):
    return AnalyticsOut(
        users=await User.find_all().count(),
        lessons=await Lesson.find_all().count(),
        games=await Game.find_all().count(),
        quizzes=await Quiz.find_all().count(),
        progress_entries=await ProgressEntry.find_all().count(),
    )
