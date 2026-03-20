from fastapi import APIRouter, Depends, HTTPException, Query
from app.api.v1.deps import get_current_user, require_roles
from app.models.course import Course
from app.schemas.schemas import CourseCreateIn, CourseOut
from app.models.user import User

router = APIRouter()

@router.get("/", response_model=list[CourseOut])
async def list_courses(q: str | None = None, user: User = Depends(get_current_user)):
    query = Course.find_all()
    if q:
        query = Course.find(Course.title.regex(q, "i"))
    docs = await query.to_list()
    return [CourseOut(id=str(d.id), title=d.title, description=d.description, created_at=d.created_at) for d in docs]

@router.post("/", response_model=CourseOut)
async def create_course(payload: CourseCreateIn, admin: User = Depends(require_roles(["admin"]))):
    doc = Course(title=payload.title, description=payload.description)
    await doc.insert()
    return CourseOut(id=str(doc.id), title=doc.title, description=doc.description, created_at=doc.created_at)

@router.get("/{course_id}", response_model=CourseOut)
async def get_course(course_id: str, user: User = Depends(get_current_user)):
    doc = await Course.get(course_id)
    if not doc:
        raise HTTPException(404, "Not found")
    return CourseOut(id=str(doc.id), title=doc.title, description=doc.description, created_at=doc.created_at)

@router.put("/{course_id}", response_model=CourseOut)
async def update_course(course_id: str, payload: CourseCreateIn, admin: User = Depends(require_roles(["admin"]))):
    doc = await Course.get(course_id)
    if not doc:
        raise HTTPException(404, "Not found")
    doc.title = payload.title
    doc.description = payload.description
    await doc.save()
    return CourseOut(id=str(doc.id), title=doc.title, description=doc.description, created_at=doc.created_at)

@router.delete("/{course_id}")
async def delete_course(course_id: str, admin: User = Depends(require_roles(["admin"]))):
    doc = await Course.get(course_id)
    if not doc:
        raise HTTPException(404, "Not found")
    await doc.delete()
    return {"message": "deleted"}
