"""Custom exception classes for the application"""


class ApplicationError(Exception):
    """Base exception for the application"""
    
    def __init__(self, message: str, status_code: int = 500):
        """
        Initialize exception
        
        Args:
            message: Error message
            status_code: HTTP status code
        """
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)


class UserNotFoundError(ApplicationError):
    """Raised when a user is not found"""
    
    def __init__(self, user_id: int):
        super().__init__(
            message=f"User with id {user_id} not found",
            status_code=404
        )


class TaskNotFoundError(ApplicationError):
    """Raised when a task is not found"""
    
    def __init__(self, task_id: int):
        super().__init__(
            message=f"Task with id {task_id} not found",
            status_code=404
        )


class DuplicateUserError(ApplicationError):
    """Raised when trying to create a user with existing username"""
    
    def __init__(self, username: str):
        super().__init__(
            message=f"Username '{username}' already exists",
            status_code=409
        )


class InvalidCredentialsError(ApplicationError):
    """Raised when login credentials are invalid"""
    
    def __init__(self):
        super().__init__(
            message="Invalid username or password",
            status_code=401
        )


class ValidationError(ApplicationError):
    """Raised when validation fails"""
    
    def __init__(self, message: str):
        super().__init__(
            message=message,
            status_code=422
        )


class FileOperationError(ApplicationError):
    """Raised when file operation fails"""
    
    def __init__(self, message: str):
        super().__init__(
            message=message,
            status_code=500
        )
