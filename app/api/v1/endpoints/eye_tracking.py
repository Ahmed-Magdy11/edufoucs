from fastapi import APIRouter, Depends, HTTPException
from datetime import datetime, timezone
from app.api.v1.deps import get_current_user
from app.models.eye_tracking import EyeTrackingSession
from app.schemas.schemas import EyeSessionStartIn, EyeSessionDataIn, EyeSessionOut
from app.models.user import User

router = APIRouter()

@router.post("/sessions/start", response_model=EyeSessionOut)
async def start_session(payload: EyeSessionStartIn, user: User = Depends(get_current_user)):
    s = EyeTrackingSession(user_id=str(user.id), device=payload.device)
    await s.insert()
    return EyeSessionOut(id=str(s.id), user_id=s.user_id, started_at=s.started_at, ended_at=s.ended_at, device=s.device)

@router.put("/sessions/{session_id}/data")
async def add_data(session_id: str, payload: EyeSessionDataIn, user: User = Depends(get_current_user)):
    s = await EyeTrackingSession.get(session_id)
    if not s or s.user_id != str(user.id):
        raise HTTPException(404, "Not found")
    s.gaze_points.extend(payload.gaze_points)
    await s.save()
    return {"message": "data added", "points": len(s.gaze_points)}

@router.post("/sessions/{session_id}/end", response_model=EyeSessionOut)
async def end_session(session_id: str, user: User = Depends(get_current_user)):
    s = await EyeTrackingSession.get(session_id)
    if not s or s.user_id != str(user.id):
        raise HTTPException(404, "Not found")
    s.ended_at = datetime.now(timezone.utc)
    await s.save()
    return EyeSessionOut(id=str(s.id), user_id=s.user_id, started_at=s.started_at, ended_at=s.ended_at, device=s.device)

@router.get("/sessions", response_model=list[EyeSessionOut])
async def list_sessions(user: User = Depends(get_current_user)):
    docs = await EyeTrackingSession.find(EyeTrackingSession.user_id == str(user.id)).sort(-EyeTrackingSession.started_at).to_list()
    return [EyeSessionOut(id=str(d.id), user_id=d.user_id, started_at=d.started_at, ended_at=d.ended_at, device=d.device) for d in docs]

@router.get("/sessions/{session_id}/gaze")
async def session_gaze(session_id: str, user: User = Depends(get_current_user)):
    s = await EyeTrackingSession.get(session_id)
    if not s or s.user_id != str(user.id):
        raise HTTPException(404, "Not found")
    return {"session_id": str(s.id), "gaze_points": s.gaze_points}
