from fastapi import APIRouter, Depends, HTTPException, Query
from datetime import datetime, timezone
from app.api.v1.deps import get_current_user, require_roles
from app.schemas.schemas import ProgressCreateIn, ProgressEntryOut, UserStatsOut
from app.models.progress import ProgressEntry, UserStats, ProgressLog
from app.models.user import User
from app.services.reward_service import evaluate_rewards

router = APIRouter()

async def _get_or_create_stats(user_id: str) -> UserStats:
    stats = await UserStats.find_one(UserStats.user_id == user_id)
    if not stats:
        stats = UserStats(user_id=user_id)
        await stats.insert()
    return stats

@router.post("/", response_model=ProgressEntryOut)
async def add_progress(payload: ProgressCreateIn, user: User = Depends(get_current_user)):
    entry = ProgressEntry(
        user_id=str(user.id),
        kind=payload.kind,
        ref_id=payload.ref_id,
        attention_score=payload.attention_score,
    )
    await entry.insert()

    # Keep progress_logs compatible for lessons
    if payload.kind == "lesson":
        pl = ProgressLog(user_id=str(user.id), lesson_id=payload.ref_id, attention_score=payload.attention_score)
        await pl.insert()

    stats = await _get_or_create_stats(str(user.id))
    # basic points system
    points = 10
    if payload.attention_score is not None:
        points += max(0, min(100, payload.attention_score)) // 10

    if payload.kind == "lesson":
        stats.lessons_completed += 1
    elif payload.kind == "game":
        stats.games_completed += 1
    elif payload.kind == "quiz":
        stats.quizzes_completed += 1
    stats.total_points += points
    stats.updated_at = datetime.now(timezone.utc)
    await stats.save()

    # Evaluate rewards async (still awaited for simplicity)
    await evaluate_rewards(user)

    return ProgressEntryOut(
        id=str(entry.id),
        user_id=entry.user_id,
        kind=entry.kind,
        ref_id=entry.ref_id,
        attention_score=entry.attention_score,
        completed_at=entry.completed_at,
    )

@router.get("/history", response_model=list[ProgressEntryOut])
async def my_history(limit: int = 50, user: User = Depends(get_current_user)):
    docs = await ProgressEntry.find(ProgressEntry.user_id == str(user.id)).sort(-ProgressEntry.completed_at).limit(limit).to_list()
    return [ProgressEntryOut(id=str(d.id), user_id=d.user_id, kind=d.kind, ref_id=d.ref_id, attention_score=d.attention_score, completed_at=d.completed_at) for d in docs]

@router.get("/stats", response_model=UserStatsOut)
async def my_stats(user: User = Depends(get_current_user)):
    stats = await _get_or_create_stats(str(user.id))
    return UserStatsOut(
        user_id=stats.user_id,
        lessons_completed=stats.lessons_completed,
        games_completed=stats.games_completed,
        quizzes_completed=stats.quizzes_completed,
        total_points=stats.total_points,
        updated_at=stats.updated_at,
    )

@router.get("/child/{child_id}/stats", response_model=UserStatsOut)
async def child_stats(child_id: str, parent: User = Depends(require_roles(["parent","admin"]))):
    # In this v2, child_id is a ChildProfile id. We map stats by child profile id only if you create child users.
    # For now, treat it as user_id for stats to keep API functional.
    stats = await _get_or_create_stats(child_id)
    return UserStatsOut(
        user_id=stats.user_id,
        lessons_completed=stats.lessons_completed,
        games_completed=stats.games_completed,
        quizzes_completed=stats.quizzes_completed,
        total_points=stats.total_points,
        updated_at=stats.updated_at,
    )

@router.get("/child/{child_id}/history", response_model=list[ProgressEntryOut])
async def child_history(child_id: str, parent: User = Depends(require_roles(["parent","admin"]))):
    docs = await ProgressEntry.find(ProgressEntry.user_id == child_id).sort(-ProgressEntry.completed_at).limit(100).to_list()
    return [ProgressEntryOut(id=str(d.id), user_id=d.user_id, kind=d.kind, ref_id=d.ref_id, attention_score=d.attention_score, completed_at=d.completed_at) for d in docs]
