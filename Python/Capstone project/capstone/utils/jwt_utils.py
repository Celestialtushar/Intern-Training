import logging
from datetime import datetime, timedelta, timezone

import jwt

from config import settings

logger = logging.getLogger(__name__)


def create_access_token(user_id: int, username: str, role: str) -> str:
    """
    Generate JWT access token with user info and expiration.
    
    Args:
        user_id: The user's database ID
        username: The user's username
        role: The user's role (e.g., 'user', 'admin')
    
    Returns:
        Encoded JWT token as string
    """
    expires_delta = timedelta(hours=settings.JWT_EXPIRATION_HOURS)
    expire = datetime.now(timezone.utc) + expires_delta
    
    payload = {
        "sub": username,
        "user_id": user_id,
        "role": role,
        "exp": expire,
        "iat": datetime.now(timezone.utc),
    }
    
    token = jwt.encode(
        payload,
        settings.JWT_SECRET_KEY,
        algorithm=settings.JWT_ALGORITHM,
    )
    logger.debug(f"Token created for user {username} (expire={expire})")
    return token


def decode_access_token(token: str) -> dict:
    """
    Verify and decode JWT token.
    
    Args:
        token: The JWT token string
    
    Returns:
        Decoded token payload as dict
    
    Raises:
        AppException: If token is expired or invalid
    """
    try:
        payload = jwt.decode(
            token,
            settings.JWT_SECRET_KEY,
            algorithms=[settings.JWT_ALGORITHM],
        )
        return payload
    except jwt.ExpiredSignatureError:
        logger.warning("Token has expired")
        from exceptions.custom_exceptions import AppException
        raise AppException("Token has expired", status_code=401)
    except jwt.InvalidTokenError as e:
        logger.warning(f"Invalid token: {e}")
        from exceptions.custom_exceptions import AppException
        raise AppException("Invalid token", status_code=401)
