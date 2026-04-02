"""User router - HTTP request/response handling (SRP)"""
import logging
from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends, status
from ..models.schemas import UserCreate, UserLogin, UserResponse, UserListResponse
from ..services.user_service import UserService
from ..repositories.sqlalchemy_repository import SQLAlchemyRepository
from ..database import get_db
from ..config import settings
from ..exceptions.custom_exceptions import ApplicationError

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/users", tags=["users"])


def get_repository(db: Session = Depends(get_db)) -> SQLAlchemyRepository:
    """Dependency injection - provide SQLAlchemy repository instance"""
    return SQLAlchemyRepository(db)


def get_user_service(repository: SQLAlchemyRepository = Depends(get_repository)) -> UserService:
    """Dependency injection - provide service instance"""
    return UserService(repository)


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register_user(
    user_data: UserCreate,
    service: UserService = Depends(get_user_service),
) -> UserResponse:
    """
    Register a new user
    
    - **username**: 3-30 characters
    - **email**: Valid email format
    - **password**: Minimum 8 characters
    
    Returns 201 with user data (password excluded)
    """
    return service.register_user(user_data)


@router.post("/login", response_model=UserResponse, status_code=status.HTTP_200_OK)
async def login_user(
    login_data: UserLogin,
    service: UserService = Depends(get_user_service),
) -> UserResponse:
    """
    Login user with username and password
    
    Returns 200 with user data if credentials are valid
    """
    return service.login_user(login_data)


@router.get("", response_model=UserListResponse, status_code=status.HTTP_200_OK)
async def list_users(
    service: UserService = Depends(get_user_service),
) -> UserListResponse:
    """
    List all users
    
    Returns list of all registered users
    """
    users = service.get_all_users()
    return UserListResponse(users=users, total=len(users))


@router.get("/{user_id}", response_model=UserResponse, status_code=status.HTTP_200_OK)
async def get_user(
    user_id: int,
    service: UserService = Depends(get_user_service),
) -> UserResponse:
    """
    Get user by ID
    
    Returns user if found, 404 otherwise
    """
    return service.get_user_by_id(user_id)


@router.delete("/{user_id}", status_code=status.HTTP_200_OK)
async def delete_user(
    user_id: int,
    service: UserService = Depends(get_user_service),
) -> dict:
    """
    Delete user by ID
    
    Returns 200 if deleted, 404 if not found
    """
    return service.delete_user(user_id)
