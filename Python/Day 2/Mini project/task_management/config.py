"""Configuration management using Pydantic Settings"""
from pydantic_settings import BaseSettings
from pathlib import Path
import os


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""
    
    # Application settings
    APP_NAME: str = "Task Management API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    
    # Server settings
    HOST: str = "127.0.0.1"
    PORT: int = 8000
    
    # File paths
    BASE_DIR: Path = Path(__file__).parent
    DATA_DIR: Path = BASE_DIR / "data"
    LOGS_DIR: Path = BASE_DIR / "logs"
    
    # File storage
    TASKS_FILE: Path = DATA_DIR / "tasks.json"
    USERS_FILE: Path = DATA_DIR / "users.json"
    LOG_FILE: Path = LOGS_DIR / "app.log"
    NOTIFICATIONS_LOG_FILE: Path = Path(__file__).parent / "notifications.log"
    
    # Database
    DATABASE_URL: str = "postgresql://postgres:password@localhost:5432/postgres"
    
    # Security
    PASSWORD_MIN_LENGTH: int = 8
    USERNAME_MIN_LENGTH: int = 3
    USERNAME_MAX_LENGTH: int = 30
    EMAIL_PATTERN: str = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    
    # Task settings
    TASK_TITLE_MIN_LENGTH: int = 3
    TASK_TITLE_MAX_LENGTH: int = 100
    TASK_DESCRIPTION_MAX_LENGTH: int = 500
    
    # Pagination
    DEFAULT_PAGE: int = 1
    DEFAULT_LIMIT: int = 10
    MAX_LIMIT: int = 100
    
    # Logging
    LOG_FORMAT: str = "[%(asctime)s] - %(levelname)s - %(name)s - %(message)s"
    LOG_DATE_FORMAT: str = "%Y-%m-%d %H:%M:%S"
    LOG_LEVEL: str = "INFO"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


# Singleton instance
settings = Settings()
