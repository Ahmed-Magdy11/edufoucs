from fastapi import APIRouter, Depends, HTTPException
from app.api.v1.deps import get_current_user, require_roles
from app.models.reward import Reward, UserReward
from app.schemas.schemas import RewardCreateIn, RewardOut, UserRewardOut, MessageOut
from app.models.user import User

router = APIRouter()

@router.get("/my", response_model=list[UserRewardOut])
async def my_rewards(user: User = Depends(get_current_user)):
    docs = await UserReward.find(UserReward.user_id == str(user.id)).sort(-UserReward.granted_at).to_list()
    return [UserRewardOut(id=str(d.id), user_id=d.user_id, reward_id=d.reward_id, title=d.title, seen=d.seen, granted_at=d.granted_at) for d in docs]

@router.post("/my/seen", response_model=MessageOut)
async def mark_seen(user: User = Depends(get_current_user)):
    docs = await UserReward.find(UserReward.user_id == str(user.id), UserReward.seen == False).to_list()
    for d in docs:
        d.seen = True
        await d.save()
    return MessageOut(message="Marked all as seen")

@router.get("/", response_model=list[RewardOut])
async def list_rewards(admin: User = Depends(require_roles(["admin"]))):
    docs = await Reward.find_all().to_list()
    return [RewardOut(id=str(d.id), title=d.title, description=d.description, required_points=d.required_points, created_at=d.created_at) for d in docs]

@router.post("/", response_model=RewardOut)
async def create_reward(payload: RewardCreateIn, admin: User = Depends(require_roles(["admin"]))):
    doc = Reward(title=payload.title, description=payload.description, required_points=payload.required_points)
    await doc.insert()
    return RewardOut(id=str(doc.id), title=doc.title, description=doc.description, required_points=doc.required_points, created_at=doc.created_at)

@router.put("/{reward_id}", response_model=RewardOut)
async def update_reward(reward_id: str, payload: RewardCreateIn, admin: User = Depends(require_roles(["admin"]))):
    doc = await Reward.get(reward_id)
    if not doc:
        raise HTTPException(404, "Not found")
    doc.title = payload.title
    doc.description = payload.description
    doc.required_points = payload.required_points
    await doc.save()
    return RewardOut(id=str(doc.id), title=doc.title, description=doc.description, required_points=doc.required_points, created_at=doc.created_at)

@router.delete("/{reward_id}")
async def delete_reward(reward_id: str, admin: User = Depends(require_roles(["admin"]))):
    doc = await Reward.get(reward_id)
    if not doc:
        raise HTTPException(404, "Not found")
    await doc.delete()
    return {"message": "deleted"}
