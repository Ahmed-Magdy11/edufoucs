from fastapi import APIRouter, Depends, HTTPException
from app.api.v1.deps import get_current_user, require_roles
from app.models.child_profile import ChildProfile
from app.schemas.schemas import ChildCreateIn, ChildUpdateIn, ChildOut
from app.models.user import User

router = APIRouter()

@router.get("/", response_model=list[ChildOut])
async def list_children(parent: User = Depends(require_roles(["parent","admin"]))):
    docs = await ChildProfile.find(ChildProfile.parent_id == str(parent.id)).to_list()
    return [ChildOut(id=str(d.id), parent_id=d.parent_id, name=d.name, age=d.age, disability=d.disability, created_at=d.created_at) for d in docs]

@router.post("/", response_model=ChildOut)
async def create_child(payload: ChildCreateIn, parent: User = Depends(require_roles(["parent","admin"]))):
    doc = ChildProfile(parent_id=str(parent.id), name=payload.name, age=payload.age, disability=payload.disability)
    await doc.insert()
    return ChildOut(id=str(doc.id), parent_id=doc.parent_id, name=doc.name, age=doc.age, disability=doc.disability, created_at=doc.created_at)

@router.get("/{child_id}", response_model=ChildOut)
async def get_child(child_id: str, parent: User = Depends(require_roles(["parent","admin"]))):
    doc = await ChildProfile.get(child_id)
    if not doc:
        raise HTTPException(404, "Not found")
    if parent.role != "admin" and doc.parent_id != str(parent.id):
        raise HTTPException(403, "Forbidden")
    return ChildOut(id=str(doc.id), parent_id=doc.parent_id, name=doc.name, age=doc.age, disability=doc.disability, created_at=doc.created_at)

@router.put("/{child_id}", response_model=ChildOut)
async def update_child(child_id: str, payload: ChildUpdateIn, parent: User = Depends(require_roles(["parent","admin"]))):
    doc = await ChildProfile.get(child_id)
    if not doc:
        raise HTTPException(404, "Not found")
    if parent.role != "admin" and doc.parent_id != str(parent.id):
        raise HTTPException(403, "Forbidden")
    for k,v in payload.model_dump(exclude_unset=True).items():
        setattr(doc, k, v)
    await doc.save()
    return ChildOut(id=str(doc.id), parent_id=doc.parent_id, name=doc.name, age=doc.age, disability=doc.disability, created_at=doc.created_at)

@router.delete("/{child_id}")
async def delete_child(child_id: str, parent: User = Depends(require_roles(["parent","admin"]))):
    doc = await ChildProfile.get(child_id)
    if not doc:
        raise HTTPException(404, "Not found")
    if parent.role != "admin" and doc.parent_id != str(parent.id):
        raise HTTPException(403, "Forbidden")
    await doc.delete()
    return {"message": "deleted"}
