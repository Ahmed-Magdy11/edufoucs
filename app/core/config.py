from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    APP_NAME: str = "Edufoucs"
    APP_VERSION: str = ""  
    DEBUG: bool = True

    ENABLE_DOCS: bool = True
    DOCS_URL: Optional[str] = "/docs"
    OPENAPI_URL: Optional[str] = "/api-schema"

    SECRET_KEY: str = "change-this-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440

    MONGODB_URL: str = "mongodb://localhost:27017"
    DATABASE_NAME: str = "adhd_app_db"

    UPLOAD_DIR: str = "uploads"
    MAX_FILE_SIZE_MB: int = 50

    FIREBASE_CREDENTIALS_PATH: Optional[str] = None

    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
