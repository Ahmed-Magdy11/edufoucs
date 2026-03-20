from fastapi import APIRouter, Depends, HTTPException
from app.api.v1.deps import get_current_user, require_roles
from app.models.lesson import Lesson
from app.schemas.schemas import LessonCreateIn, LessonOut
from app.models.user import User

router = APIRouter()

@router.get("/", response_model=list[LessonOut])
async def list_lessons(subject: str | None = None, difficulty: str | None = None, user: User = Depends(get_current_user)):
    q = {}
    if subject: q["subject"] = subject
    if difficulty: q["difficulty"] = difficulty
    docs = await Lesson.find(q).to_list() if q else await Lesson.find_all().to_list()
    return [LessonOut(id=str(d.id), course_id=d.course_id, title=d.title, subject=d.subject, difficulty=d.difficulty, steps=d.steps, created_at=d.created_at) for d in docs]

@router.get("/{lesson_id}", response_model=LessonOut)
async def get_lesson(lesson_id: str, user: User = Depends(get_current_user)):
    doc = await Lesson.get(lesson_id)
    if not doc:
        raise HTTPException(404, "Not found")
    return LessonOut(id=str(doc.id), course_id=doc.course_id, title=doc.title, subject=doc.subject, difficulty=doc.difficulty, steps=doc.steps, created_at=doc.created_at)

@router.post("/", response_model=LessonOut)
async def create_lesson(payload: LessonCreateIn, admin: User = Depends(require_roles(["admin"]))):
    doc = Lesson(course_id=payload.course_id, title=payload.title, subject=payload.subject, difficulty=payload.difficulty, steps=payload.steps)
    await doc.insert()
    return LessonOut(id=str(doc.id), course_id=doc.course_id, title=doc.title, subject=doc.subject, difficulty=doc.difficulty, steps=doc.steps, created_at=doc.created_at)

@router.put("/{lesson_id}", response_model=LessonOut)
async def update_lesson(lesson_id: str, payload: LessonCreateIn, admin: User = Depends(require_roles(["admin"]))):
    doc = await Lesson.get(lesson_id)
    if not doc:
        raise HTTPException(404, "Not found")
    doc.course_id = payload.course_id
    doc.title = payload.title
    doc.subject = payload.subject
    doc.difficulty = payload.difficulty
    doc.steps = payload.steps
    await doc.save()
    return LessonOut(id=str(doc.id), course_id=doc.course_id, title=doc.title, subject=doc.subject, difficulty=doc.difficulty, steps=doc.steps, created_at=doc.created_at)

@router.delete("/{lesson_id}")
async def delete_lesson(lesson_id: str, admin: User = Depends(require_roles(["admin"]))):
    doc = await Lesson.get(lesson_id)
    if not doc:
        raise HTTPException(404, "Not found")
    await doc.delete()
    return {"message": "deleted"}
