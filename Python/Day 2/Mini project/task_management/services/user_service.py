"""User service - Business logic for user operations (SRP)"""
import logging
import hashlib
from typing import List, Optional
from ..repositories.base_repository import BaseRepository
from ..models.schemas import UserCreate, UserLogin, UserResponse
from ..exceptions.custom_exceptions import (
    UserNotFoundError,
    DuplicateUserError,
    InvalidCredentialsError,
)

logger = logging.getLogger(__name__)


class UserService:
    """Service layer for user operations - implements SRP"""
    
    def __init__(self, repository: BaseRepository):
        """
        Initialize user service with repository
        
        Args:
            repository: Repository instance (DIP principle)
        """
        self.repository = repository
    
    @staticmethod
    def hash_password(password: str) -> str:
        """
        Hash password using SHA256
        
        Args:
            password: Plain text password
            
        Returns:
            Hashed password
        """
        return hashlib.sha256(password.encode()).hexdigest()
    
    def register_user(self, user_data: UserCreate) -> UserResponse:
        """
        Register a new user (SRP - business logic only)
        
        Args:
            user_data: User creation data
            
        Returns:
            Created user response
            
        Raises:
            DuplicateUserError: If username already exists
        """
        # Check for duplicate username
        existing_users = self.repository.find_all('users')
        if any(u['username'].lower() == user_data.username.lower() for u in existing_users):
            logger.warning(f"Duplicate username: '{user_data.username}'")
            raise DuplicateUserError(user_data.username)
        
        # Generate new ID
        new_id = max([u['id'] for u in existing_users], default=0) + 1
        
        # Create user record
        user_record = {
            'id': new_id,
            'username': user_data.username,
            'email': user_data.email,
            'password': self.hash_password(user_data.password),
            'created_at': self._get_current_timestamp(),
        }
        
        # Save to repository
        existing_users.append(user_record)
        self.repository.save('users', existing_users)
        
        logger.info(f"User '{user_data.username}' registered")
        
        # Return response (exclude password)
        return UserResponse(
            id=user_record['id'],
            username=user_record['username'],
            email=user_record['email'],
            created_at=user_record['created_at'],
        )
    
    def login_user(self, login_data: UserLogin) -> UserResponse:
        """
        Authenticate user (SRP - business logic only)
        
        Args:
            login_data: Login credentials
            
        Returns:
            User response if credentials are valid
            
        Raises:
            InvalidCredentialsError: If credentials are invalid
        """
        # Find user by username
        users = self.repository.find_all('users')
        user = next(
            (u for u in users if u['username'].lower() == login_data.username.lower()),
            None
        )
        
        if not user or user['password'] != self.hash_password(login_data.password):
            logger.warning(f"Login failed for username: '{login_data.username}'")
            raise InvalidCredentialsError()
        
        logger.info(f"User '{login_data.username}' logged in")
        
        return UserResponse(
            id=user['id'],
            username=user['username'],
            email=user['email'],
            created_at=user['created_at'],
        )
    
    def get_all_users(self) -> List[UserResponse]:
        """
        Get all users
        
        Returns:
            List of user responses
        """
        users = self.repository.find_all('users')
        return [
            UserResponse(
                id=u['id'],
                username=u['username'],
                email=u['email'],
                created_at=u['created_at'],
            )
            for u in users
        ]
    
    def get_user_by_id(self, user_id: int) -> UserResponse:
        """
        Get user by ID
        
        Args:
            user_id: User ID
            
        Returns:
            User response
            
        Raises:
            UserNotFoundError: If user not found
        """
        user = self.repository.find_by_id('users', user_id)
        if not user:
            logger.error(f"User with id {user_id} not found")
            raise UserNotFoundError(user_id)
        
        return UserResponse(
            id=user['id'],
            username=user['username'],
            email=user['email'],
            created_at=user['created_at'],
        )
    
    def delete_user(self, user_id: int) -> dict:
        """
        Delete user by ID
        
        Args:
            user_id: User ID
            
        Returns:
            Deletion status
            
        Raises:
            UserNotFoundError: If user not found
        """
        user = self.repository.find_by_id('users', user_id)
        if not user:
            logger.error(f"User with id {user_id} not found")
            raise UserNotFoundError(user_id)
        
        self.repository.delete('users', user_id)
        logger.info(f"User with id {user_id} deleted")
        
        return {'message': f"User with id {user_id} has been deleted"}
    
    @staticmethod
    def _get_current_timestamp() -> str:
        """Get current timestamp in ISO format"""
        from datetime import datetime
        return datetime.now().isoformat()
