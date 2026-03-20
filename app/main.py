from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.core.config import settings
from app.core.database import init_db, close_db
from app.api.v1.router import api_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()          # Connect to the database
    yield
    await close_db()        # Close the database connection


# Enable or disable Swagger UI and OpenAPI schema based on settings
docs_url = settings.DOCS_URL if settings.ENABLE_DOCS else None
openapi_url = settings.OPENAPI_URL if settings.ENABLE_DOCS else None

app = FastAPI(
    # title=settings.APP_NAME,
    # version=settings.APP_VERSION,
    description="Edufoucs",
    docs_url=docs_url,
    redoc_url=None,
    openapi_url=openapi_url,
    lifespan=lifespan
)

# Allows requests from any origin (useful for frontend integration)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include all version 1 API routes
app.include_router(api_router)


# Provides basic app info and collection names
@app.get("/")
async def root():
    return {
        "app": settings.APP_NAME,
        "status": "running",
        "docs": docs_url,
        "schema": openapi_url,
        "collections": [
            "users","child_profiles","courses","lessons","enrollments",
            "games","quizzes","progress_entries","progress_logs","user_stats",
            "rewards","user_rewards","notifications","eye_tracking_sessions",
            "accessibility_profiles","transactions"
        ],
    }

# Simple endpoint to check if API is running
# @app.get("/health", tags=["Health"])
# async def health():
#     return {"status": "healthy"}
