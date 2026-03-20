from typing import Optional, List, Any, Dict
from datetime import datetime
from pydantic import BaseModel, Field, EmailStr

class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"

class MessageOut(BaseModel):
    message: str

class PaginationOut(BaseModel):
    items: List[Any]
    total: int
    page: int
    page_size: int

# Auth
class RegisterIn(BaseModel):
    name: str
    email: EmailStr
    password: str = Field(min_length=6)
    role: str = Field(default="student")  # student | parent | admin
    disability: Optional[str] = None  # e.g. "adhd" | "disabled"

class LoginIn(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: str
    name: str
    email: EmailStr
    role: str
    parent_id: Optional[str] = None
    disability: Optional[str] = None
    is_active: bool = True
    created_at: datetime

class UserUpdateIn(BaseModel):
    name: Optional[str] = None
    disability: Optional[str] = None
    fcm_token: Optional[str] = None

class ChangePasswordIn(BaseModel):
    old_password: str
    new_password: str = Field(min_length=6)

# Child profile
class ChildCreateIn(BaseModel):
    name: str
    age: Optional[int] = None
    disability: Optional[str] = None

class ChildUpdateIn(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    disability: Optional[str] = None

class ChildOut(BaseModel):
    id: str
    parent_id: str
    name: str
    age: Optional[int] = None
    disability: Optional[str] = None
    created_at: datetime

# Course / Lesson
class CourseCreateIn(BaseModel):
    title: str
    description: Optional[str] = None

class CourseOut(BaseModel):
    id: str
    title: str
    description: Optional[str] = None
    created_at: datetime

class LessonStep(BaseModel):
    title: str
    content: str

class LessonCreateIn(BaseModel):
    course_id: str
    title: str
    subject: Optional[str] = None
    difficulty: Optional[str] = None
    steps: List[LessonStep] = []

class LessonOut(BaseModel):
    id: str
    course_id: str
    title: str
    subject: Optional[str] = None
    difficulty: Optional[str] = None
    steps: List[LessonStep] = []
    created_at: datetime

# Games
class GameLevelData(BaseModel):
    level: int
    data: Dict[str, Any] = {}

class GameCreateIn(BaseModel):
    title: str
    category: Optional[str] = None
    levels: List[GameLevelData] = []

class GameOut(BaseModel):
    id: str
    title: str
    category: Optional[str] = None
    levels: List[GameLevelData] = []
    created_at: datetime

# Quizzes
class QuizQuestion(BaseModel):
    question: str
    choices: List[str]
    correct_index: int

class QuizCreateIn(BaseModel):
    title: str
    lesson_id: Optional[str] = None
    questions: List[QuizQuestion] = []

class QuizOut(BaseModel):
    id: str
    title: str
    lesson_id: Optional[str] = None
    questions: List[QuizQuestion] = []
    created_at: datetime

class QuizSubmitIn(BaseModel):
    answers: List[int]

class QuizSubmitOut(BaseModel):
    score: int
    total: int
    correct: int

# Progress
class ProgressCreateIn(BaseModel):
    kind: str = Field(description="lesson|game|quiz")
    ref_id: str = Field(description="lesson_id|game_id|quiz_id")
    attention_score: Optional[int] = None
    completed: bool = True

class ProgressEntryOut(BaseModel):
    id: str
    user_id: str
    kind: str
    ref_id: str
    attention_score: Optional[int] = None
    completed_at: datetime

class UserStatsOut(BaseModel):
    user_id: str
    lessons_completed: int
    games_completed: int
    quizzes_completed: int
    total_points: int
    updated_at: datetime

# Rewards
class RewardCreateIn(BaseModel):
    title: str
    description: Optional[str] = None
    required_points: int = 0

class RewardOut(BaseModel):
    id: str
    title: str
    description: Optional[str] = None
    required_points: int
    created_at: datetime

class UserRewardOut(BaseModel):
    id: str
    user_id: str
    reward_id: str
    title: str
    seen: bool
    granted_at: datetime

# Notifications
class NotificationOut(BaseModel):
    id: str
    user_id: str
    title: str
    body: str
    read: bool
    created_at: datetime

# Eye tracking
class EyeSessionStartIn(BaseModel):
    device: Optional[str] = None

class EyeSessionDataIn(BaseModel):
    gaze_points: List[Dict[str, Any]] = []

class EyeSessionOut(BaseModel):
    id: str
    user_id: str
    started_at: datetime
    ended_at: Optional[datetime] = None
    device: Optional[str] = None

# Admin
class AdminUserCreateIn(BaseModel):
    name: str
    email: EmailStr
    password: str = Field(min_length=6)
    role: str = "student"
    disability: Optional[str] = None

class ToggleActiveOut(BaseModel):
    id: str
    is_active: bool

class AnalyticsOut(BaseModel):
    users: int
    lessons: int
    games: int
    quizzes: int
    progress_entries: int
