# Edufoucs ADHD & Disability Support App — Backend v2.0

FastAPI + MongoDB Atlas (Beanie)

## Run
```bash
pip install -r requirements.txt
cp .env.example .env
# edit .env with your Atlas URL
python -m uvicorn main:app --reload
```

Docs:
- http://127.0.0.1:8000/docs
Schema:
- http://127.0.0.1:8000/api-schema

## Notes
- JWT Auth via `/api/v1/auth/login`
- Admin-only endpoints under `/api/v1/admin/*`
