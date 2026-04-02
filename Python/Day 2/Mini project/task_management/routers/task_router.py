"""Task router - HTTP request/response handling (SRP)"""
import logging
from typing import Optional
from datetime import datetime
from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends, status, Query, BackgroundTasks
from ..models.schemas import (
    TaskCreate,
    TaskUpdate,
    TaskPatch,
    TaskResponse,
    TaskListResponse,
)
from ..models.enums import TaskStatus, TaskPriority
from ..services.task_service import TaskService
from ..repositories.sqlalchemy_repository import SQLAlchemyRepository
from ..database import get_db
from ..config import settings

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/tasks", tags=["tasks"])


# ==================== Background Task Functions ====================

def log_task_notification(task_title: str, owner: str) -> None:
    """
    Log task creation notification to notifications.log
    
    This runs in the background and doesn't block the response
    
    Args:
        task_title: Title of the created task
        owner: Username of task owner
    """
    try:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        notification = f"[{timestamp}] Task '{task_title}' created by {owner} — notification sent\n"
        
        with open(settings.NOTIFICATIONS_LOG_FILE, "a", encoding="utf-8") as f:
            f.write(notification)
        
        logger.info(f"Notification logged for task: {task_title}")
    except Exception as e:
        logger.error(f"Failed to log notification: {str(e)}", exc_info=True)


# ==================== Dependency Injection ====================

def get_repository(db: Session = Depends(get_db)) -> SQLAlchemyRepository:
    """Dependency injection - provide SQLAlchemy repository instance"""
    return SQLAlchemyRepository(db)


def get_task_service(repository: SQLAlchemyRepository = Depends(get_repository)) -> TaskService:
    """Dependency injection - provide service instance"""
    return TaskService(repository)


@router.post("", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
async def create_task(
    task_data: TaskCreate,
    background_tasks: BackgroundTasks,
    service: TaskService = Depends(get_task_service),
    owner: str = Query(..., min_length=1),
) -> TaskResponse:
    """
    Create a new task
    
    - **title**: 3-100 characters (required)
    - **description**: Optional, max 500 characters
    - **priority**: low, medium, or high (default: medium)
    - **owner**: Username of task owner (query parameter)
    
    Returns 201 with created task
    
    Note: Notification is logged asynchronously in the background
    """
    # Create the task
    created_task = service.create_task(task_data, owner)
    
    # Add background task to log notification
    background_tasks.add_task(log_task_notification, task_data.title, owner)
    
    return created_task


@router.get("", response_model=TaskListResponse, status_code=status.HTTP_200_OK)
async def list_tasks(
    service: TaskService = Depends(get_task_service),
    status_filter: Optional[TaskStatus] = Query(None, alias="status"),
    priority: Optional[TaskPriority] = None,
    owner: Optional[str] = None,
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
) -> TaskListResponse:
    """
    List all tasks with optional filters and pagination
    
    Query Parameters:
    - **status**: Filter by status (pending, in_progress, completed, cancelled)
    - **priority**: Filter by priority (low, medium, high)
    - **owner**: Filter by owner username
    - **page**: Page number (default: 1)
    - **limit**: Items per page (default: 10, max: 100)
    
    Returns paginated list of tasks
    """
    tasks, total, total_pages = service.get_all_tasks(
        status=status_filter,
        priority=priority,
        owner=owner,
        page=page,
        limit=limit,
    )
    
    return TaskListResponse(
        tasks=tasks,
        total=total,
        page=page,
        limit=limit,
        total_pages=total_pages,
    )


@router.get("/{task_id}", response_model=TaskResponse, status_code=status.HTTP_200_OK)
async def get_task(
    task_id: int,
    service: TaskService = Depends(get_task_service),
) -> TaskResponse:
    """
    Get task by ID
    
    Returns task if found, 404 otherwise
    """
    return service.get_task_by_id(task_id)


@router.put("/{task_id}", response_model=TaskResponse, status_code=status.HTTP_200_OK)
async def update_task(
    task_id: int,
    update_data: TaskUpdate,
    service: TaskService = Depends(get_task_service),
) -> TaskResponse:
    """
    Fully update a task (PUT)
    
    All fields are optional but at least one must be provided
    
    Returns updated task, 404 if task not found
    """
    return service.update_task(task_id, update_data)


@router.patch("/{task_id}", response_model=TaskResponse, status_code=status.HTTP_200_OK)
async def partial_update_task(
    task_id: int,
    patch_data: TaskPatch,
    service: TaskService = Depends(get_task_service),
) -> TaskResponse:
    """
    Partially update a task (PATCH)
    
    Only provided fields are updated
    
    Returns updated task, 404 if task not found
    """
    return service.partial_update_task(task_id, patch_data)


@router.delete("/{task_id}", status_code=status.HTTP_200_OK)
async def delete_task(
    task_id: int,
    service: TaskService = Depends(get_task_service),
) -> dict:
    """
    Delete task by ID
    
    Returns 200 if deleted, 404 if not found
    """
    return service.delete_task(task_id)
