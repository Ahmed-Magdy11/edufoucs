from fastapi import APIRouter, Depends, HTTPException
from app.api.v1.deps import get_current_user, require_roles
from app.models.quiz import Quiz
from app.schemas.schemas import QuizCreateIn, QuizOut, QuizSubmitIn, QuizSubmitOut
from app.models.user import User

router = APIRouter()

@router.get("/", response_model=list[QuizOut])
async def list_quizzes(user: User = Depends(get_current_user)):
    docs = await Quiz.find_all().to_list()
    return [QuizOut(id=str(d.id), title=d.title, lesson_id=d.lesson_id, questions=d.questions, created_at=d.created_at) for d in docs]

@router.get("/{quiz_id}", response_model=QuizOut)
async def get_quiz(quiz_id: str, user: User = Depends(get_current_user)):
    doc = await Quiz.get(quiz_id)
    if not doc:
        raise HTTPException(404, "Not found")
    return QuizOut(id=str(doc.id), title=doc.title, lesson_id=doc.lesson_id, questions=doc.questions, created_at=doc.created_at)

@router.post("/{quiz_id}/submit", response_model=QuizSubmitOut)
async def submit_quiz(quiz_id: str, payload: QuizSubmitIn, user: User = Depends(get_current_user)):
    doc = await Quiz.get(quiz_id)
    if not doc:
        raise HTTPException(404, "Not found")
    total = len(doc.questions)
    correct = 0
    for i, q in enumerate(doc.questions):
        if i < len(payload.answers) and payload.answers[i] == q.correct_index:
            correct += 1
    score = int((correct / total) * 100) if total else 0
    return QuizSubmitOut(score=score, total=total, correct=correct)

@router.post("/", response_model=QuizOut)
async def create_quiz(payload: QuizCreateIn, admin: User = Depends(require_roles(["admin"]))):
    doc = Quiz(title=payload.title, lesson_id=payload.lesson_id, questions=payload.questions)
    await doc.insert()
    return QuizOut(id=str(doc.id), title=doc.title, lesson_id=doc.lesson_id, questions=doc.questions, created_at=doc.created_at)

@router.put("/{quiz_id}", response_model=QuizOut)
async def update_quiz(quiz_id: str, payload: QuizCreateIn, admin: User = Depends(require_roles(["admin"]))):
    doc = await Quiz.get(quiz_id)
    if not doc:
        raise HTTPException(404, "Not found")
    doc.title = payload.title
    doc.lesson_id = payload.lesson_id
    doc.questions = payload.questions
    await doc.save()
    return QuizOut(id=str(doc.id), title=doc.title, lesson_id=doc.lesson_id, questions=doc.questions, created_at=doc.created_at)

@router.delete("/{quiz_id}")
async def delete_quiz(quiz_id: str, admin: User = Depends(require_roles(["admin"]))):
    doc = await Quiz.get(quiz_id)
    if not doc:
        raise HTTPException(404, "Not found")
    await doc.delete()
    return {"message": "deleted"}
