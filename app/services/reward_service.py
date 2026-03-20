from app.models.reward import Reward, UserReward
from app.models.user import User
from app.models.progress import UserStats

# Simple rule: every 100 points can unlock rewards based on required_points
async def evaluate_rewards(user: User) -> None:
    stats = await UserStats.find_one(UserStats.user_id == str(user.id))
    if not stats:
        return

    rewards = await Reward.find(Reward.required_points <= stats.total_points).to_list()
    if not rewards:
        return

    existing = await UserReward.find(UserReward.user_id == str(user.id)).to_list()
    existing_ids = {ur.reward_id for ur in existing}

    for r in rewards:
        rid = str(r.id)
        if rid in existing_ids:
            continue
        ur = UserReward(user_id=str(user.id), reward_id=rid, title=r.title, seen=False)
        await ur.insert()
