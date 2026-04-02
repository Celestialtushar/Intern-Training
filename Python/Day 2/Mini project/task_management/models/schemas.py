"""Pydantic schemas for request/response validation"""
from pydantic import BaseModel, Field, field_validator, EmailStr
from datetime import datetime
from typing import Optional
from .enums import TaskStatus, TaskPriority


# ==================== User Schemas ====================

class UserCreate(BaseModel):
    """Schema for user registration"""
    username: str = Field(..., min_length=3, max_length=30)
    email: EmailStr
    password: str = Field(..., min_length=8)
    
    @field_validator('username')
    @classmethod
    def username_not_empty(cls, v):
        """Validate username is not just whitespace"""
        if not v or not v.strip():
            raise ValueError('username cannot be empty or whitespace')
        return v.strip()
    
    @field_validator('password')
    @classmethod
    def password_not_empty(cls, v):
        """Validate password is not just whitespace"""
        if not v or not v.strip():
            raise ValueError('password cannot be empty or whitespace')
        return v


class UserLogin(BaseModel):
    """Schema for user login"""
    username: str
    password: str


class UserResponse(BaseModel):
    """Schema for user response (excludes password)"""
    id: int
    username: str
    email: str
    created_at: str
    
    class Config:
        from_attributes = True


class UserListResponse(BaseModel):
    """Schema for list of users"""
    users: list[UserResponse]
    total: int


# ==================== Task Schemas ====================

class TaskCreate(BaseModel):
    """Schema for creating a task"""
    title: str = Field(..., min_length=3, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    priority: TaskPriority = TaskPriority.MEDIUM
    
    @field_validator('title')
    @classmethod
    def title_not_empty(cls, v):
        """Validate title is not just whitespace"""
        if not v or not v.strip():
            raise ValueError('title cannot be empty or whitespace')
        return v.strip()
    
    @field_validator('description')
    @classmethod
    def description_strip(cls, v):
        """Strip whitespace from description"""
        if v:
            v = v.strip()
            if not v:
                return None
        return v


class TaskUpdate(BaseModel):
    """Schema for full task update"""
    title: Optional[str] = Field(None, min_length=3, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    status: Optional[TaskStatus] = None
    priority: Optional[TaskPriority] = None
    
    @field_validator('title')
    @classmethod
    def title_validation(cls, v):
        """Validate title if provided"""
        if v is not None:
            if not v or not v.strip():
                raise ValueError('title cannot be empty or whitespace')
            return v.strip()
        return v
    
    @field_validator('description')
    @classmethod
    def description_validation(cls, v):
        """Validate description if provided"""
        if v is not None:
            v = v.strip()
            if not v:
                return None
        return v


class TaskPatch(BaseModel):
    """Schema for partial task update (same as Update but more explicit)"""
    title: Optional[str] = Field(None, min_length=3, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    status: Optional[TaskStatus] = None
    priority: Optional[TaskPriority] = None
    
    @field_validator('title')
    @classmethod
    def title_validation(cls, v):
        """Validate title if provided"""
        if v is not None:
            if not v or not v.strip():
                raise ValueError('title cannot be empty or whitespace')
            return v.strip()
        return v
    
    @field_validator('description')
    @classmethod
    def description_validation(cls, v):
        """Validate description if provided"""
        if v is not None:
            v = v.strip()
            if not v:
                return None
        return v


class TaskResponse(BaseModel):
    """Schema for task response"""
    id: int
    title: str
    description: Optional[str]
    status: TaskStatus
    priority: TaskPriority
    owner: str
    created_at: str
    updated_at: str
    
    class Config:
        from_attributes = True


class TaskListResponse(BaseModel):
    """Schema for list of tasks with pagination"""
    tasks: list[TaskResponse]
    total: int
    page: int
    limit: int
    total_pages: int


# ==================== Error Schemas ====================

class ErrorResponse(BaseModel):
    """Schema for error responses"""
    error: str
    message: str
    status_code: int
    
    class Config:
        examples = {
            "example": {
                "error": "TaskNotFoundError",
                "message": "Task with id 999 not found",
                "status_code": 404,
            }
        }
