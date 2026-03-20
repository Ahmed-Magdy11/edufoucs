from fastapi import APIRouter, Depends, HTTPException, Query
from app.api.v1.deps import get_current_user, require_roles
from app.models.game import Game
from app.schemas.schemas import GameCreateIn, GameOut
from app.models.user import User

router = APIRouter()

@router.get("/", response_model=list[GameOut])
async def list_games(category: str | None = None, user: User = Depends(get_current_user)):
    query = Game.find_all()
    if category:
        query = Game.find(Game.category == category)
    docs = await query.to_list()
    return [GameOut(id=str(d.id), title=d.title, category=d.category, levels=d.levels, created_at=d.created_at) for d in docs]

@router.get("/{game_id}", response_model=GameOut)
async def get_game(game_id: str, user: User = Depends(get_current_user)):
    doc = await Game.get(game_id)
    if not doc:
        raise HTTPException(404, "Not found")
    return GameOut(id=str(doc.id), title=doc.title, category=doc.category, levels=doc.levels, created_at=doc.created_at)

@router.get("/{game_id}/data")
async def get_game_level_data(game_id: str, level: int = 1, user: User = Depends(get_current_user)):
    doc = await Game.get(game_id)
    if not doc:
        raise HTTPException(404, "Not found")
    for lv in doc.levels:
        if lv.level == level:
            return {"game_id": str(doc.id), "level": level, "data": lv.data}
    return {"game_id": str(doc.id), "level": level, "data": {}}

@router.post("/", response_model=GameOut)
async def create_game(payload: GameCreateIn, admin: User = Depends(require_roles(["admin"]))):
    doc = Game(title=payload.title, category=payload.category, levels=payload.levels)
    await doc.insert()
    return GameOut(id=str(doc.id), title=doc.title, category=doc.category, levels=doc.levels, created_at=doc.created_at)

@router.put("/{game_id}", response_model=GameOut)
async def update_game(game_id: str, payload: GameCreateIn, admin: User = Depends(require_roles(["admin"]))):
    doc = await Game.get(game_id)
    if not doc:
        raise HTTPException(404, "Not found")
    doc.title = payload.title
    doc.category = payload.category
    doc.levels = payload.levels
    await doc.save()
    return GameOut(id=str(doc.id), title=doc.title, category=doc.category, levels=doc.levels, created_at=doc.created_at)

@router.delete("/{game_id}")
async def delete_game(game_id: str, admin: User = Depends(require_roles(["admin"]))):
    doc = await Game.get(game_id)
    if not doc:
        raise HTTPException(404, "Not found")
    await doc.delete()
    return {"message": "deleted"}
