from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from decorators.jwt_auth import get_current_user
from models.schemas import LoginResponse, UserCreate, UserLogin, UserResponse, TokenResponse
from services.user_service import UserService
from utils.jwt_utils import create_access_token

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register", response_model=UserResponse, status_code=201)
def register(data: UserCreate, db: Session = Depends(get_db)):
    """Register a new user."""
    service = UserService(db)
    user = service.register(data)
    return user


@router.post("/login", response_model=LoginResponse)
def login(data: UserLogin, db: Session = Depends(get_db)):
    """Login and get JWT token."""
    service = UserService(db)
    user = service.login(data)
    
    # Generate JWT token
    token = create_access_token(
        user_id=user.id,
        username=user.username,
        role=user.role.value,
    )
    
    return LoginResponse(
        message="Login successful",
        token=TokenResponse(
            access_token=token,
            token_type="bearer",
            user_id=user.id,
            username=user.username,
            role=user.role.value,
        ),
    )


@router.get("/me", response_model=UserResponse)
def get_current_user_info(current_user = Depends(get_current_user)):
    """Get current authenticated user's profile."""
    return current_user
