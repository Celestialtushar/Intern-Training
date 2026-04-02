import logging

from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthCredentials
from sqlalchemy.orm import Session

from database import get_db
from exceptions.custom_exceptions import AppException
from models.enums import UserRole
from services.user_service import UserService
from utils.jwt_utils import decode_access_token

logger = logging.getLogger(__name__)

security = HTTPBearer()


async def get_current_user(
    credentials: HTTPAuthCredentials = Depends(security),
    db: Session = Depends(get_db),
):
    """
    Extract and verify JWT token from Authorization header.
    Returns the authenticated User object.
    
    Usage in route:
        @router.get("/me")
        def get_profile(current_user = Depends(get_current_user)):
            return current_user
    """
    token = credentials.credentials
    payload = decode_access_token(token)
    
    user_id = payload.get("user_id")
    username = payload.get("sub")
    
    if not user_id or not username:
        logger.warning("Invalid token payload")
        raise AppException("Invalid token payload", status_code=401)
    
    service = UserService(db)
    user = service.get_by_id(user_id)
    
    if not user or not user.is_active:
        logger.warning(f"User {username} not found or inactive")
        raise AppException("User not found or inactive", status_code=401)
    
    logger.debug(f"User {username} authenticated")
    return user


async def get_current_admin(
    current_user = Depends(get_current_user),
):
    """
    Ensure current user is an admin.
    Use this for admin-only endpoints.
    
    Usage in route:
        @router.get("/admin/users")
        def list_users(current_admin = Depends(get_current_admin)):
            return current_admin
    """
    if current_user.role != UserRole.admin:
        logger.warning(f"Non-admin user {current_user.username} tried admin access")
        raise AppException("Admin access required", status_code=403)
    
    return current_user
