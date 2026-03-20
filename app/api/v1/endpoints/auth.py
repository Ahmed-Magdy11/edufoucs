from fastapi import APIRouter, HTTPException, status, Depends
from app.schemas.schemas import RegisterIn, LoginIn, TokenOut, UserOut, UserUpdateIn, ChangePasswordIn, MessageOut
from app.models.user import User
from app.core.security import hash_password, verify_password, create_access_token
from app.api.v1.deps import get_current_user

router = APIRouter()

@router.post("/register", response_model=UserOut)
async def register(payload: RegisterIn):
    existing = await User.find_one(User.email == payload.email)
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    user = User(
        name=payload.name,
        email=payload.email,
        password_hash=hash_password(payload.password),
        role=payload.role,
        disability=payload.disability,
        parent_id=None,
        is_active=True,
    )
    await user.insert()
    return UserOut(
        id=str(user.id),
        name=user.name,
        email=user.email,
        role=user.role,
        parent_id=user.parent_id,
        disability=user.disability,
        is_active=user.is_active,
        created_at=user.created_at,
    )

@router.post("/login", response_model=TokenOut)
async def login(payload: LoginIn):
    user = await User.find_one(User.email == payload.email)
    if not user or not user.is_active:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    if not verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    token = create_access_token(subject=str(user.id), roles=[user.role])
    return TokenOut(access_token=token)

@router.get("/me", response_model=UserOut)
async def me(user: User = Depends(get_current_user)):
    return UserOut(
        id=str(user.id),
        name=user.name,
        email=user.email,
        role=user.role,
        parent_id=user.parent_id,
        disability=user.disability,
        is_active=user.is_active,
        created_at=user.created_at,
    )

@router.put("/me", response_model=UserOut)
async def update_me(payload: UserUpdateIn, user: User = Depends(get_current_user)):
    if payload.name is not None:
        user.name = payload.name
    if payload.disability is not None:
        user.disability = payload.disability
    if payload.fcm_token is not None:
        user.fcm_token = payload.fcm_token
    await user.save()
    return UserOut(
        id=str(user.id),
        name=user.name,
        email=user.email,
        role=user.role,
        parent_id=user.parent_id,
        disability=user.disability,
        is_active=user.is_active,
        created_at=user.created_at,
    )

@router.post("/change-password", response_model=MessageOut)
async def change_password(payload: ChangePasswordIn, user: User = Depends(get_current_user)):
    if not verify_password(payload.old_password, user.password_hash):
        raise HTTPException(status_code=400, detail="Wrong password")
    user.password_hash = hash_password(payload.new_password)
    await user.save()
    return MessageOut(message="Password changed")

@router.post("/logout", response_model=MessageOut)
async def logout():
    # Stateless JWT: client just deletes token.
    return MessageOut(message="Logged out")
