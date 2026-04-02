"""Task service - Business logic for task operations (SRP)"""
import logging
from typing import List, Optional
from ..repositories.base_repository import BaseRepository
from ..models.schemas import TaskCreate, TaskUpdate, TaskPatch, TaskResponse
from ..models.enums import TaskStatus, TaskPriority
from ..exceptions.custom_exceptions import TaskNotFoundError

logger = logging.getLogger(__name__)


class TaskService:
    """Service layer for task operations - implements SRP"""
    
    def __init__(self, repository: BaseRepository):
        """
        Initialize task service with repository
        
        Args:
            repository: Repository instance (DIP principle)
        """
        self.repository = repository
    
    def create_task(self, task_data: TaskCreate, owner: str) -> TaskResponse:
        """
        Create a new task (SRP - business logic only)
        
        Args:
            task_data: Task creation data
            owner: Username of task owner
            
        Returns:
            Created task response
        """
        # Get existing tasks
        existing_tasks = self.repository.find_all('tasks')
        
        # Generate new ID
        new_id = max([t['id'] for t in existing_tasks], default=0) + 1
        
        # Create task record
        current_time = self._get_current_timestamp()
        task_record = {
            'id': new_id,
            'title': task_data.title,
            'description': task_data.description,
            'status': TaskStatus.PENDING.value,
            'priority': task_data.priority.value,
            'owner': owner,
            'created_at': current_time,
            'updated_at': current_time,
        }
        
        # Save to repository
        existing_tasks.append(task_record)
        self.repository.save('tasks', existing_tasks)
        
        logger.info(f"Task '{task_data.title}' created by '{owner}'")
        
        return self._record_to_response(task_record)
    
    def get_all_tasks(
        self,
        status: Optional[TaskStatus] = None,
        priority: Optional[TaskPriority] = None,
        owner: Optional[str] = None,
        page: int = 1,
        limit: int = 10,
    ) -> tuple[List[TaskResponse], int, int]:
        """
        Get all tasks with optional filters and pagination
        
        Args:
            status: Filter by status
            priority: Filter by priority
            owner: Filter by owner username
            page: Page number (1-indexed)
            limit: Items per page
            
        Returns:
            Tuple of (tasks, total_count, total_pages)
        """
        # Get all tasks
        tasks = self.repository.find_all('tasks')
        
        # Apply filters
        filtered_tasks = tasks
        if status:
            filtered_tasks = [t for t in filtered_tasks if t['status'] == status.value]
        if priority:
            filtered_tasks = [t for t in filtered_tasks if t['priority'] == priority.value]
        if owner:
            filtered_tasks = [
                t for t in filtered_tasks if t['owner'].lower() == owner.lower()
            ]
        
        total_count = len(filtered_tasks)
        
        # Apply pagination
        skip = (page - 1) * limit
        paginated_tasks = filtered_tasks[skip : skip + limit]
        
        total_pages = (total_count + limit - 1) // limit
        
        task_responses = [self._record_to_response(t) for t in paginated_tasks]
        
        logger.info(f"Retrieved {len(paginated_tasks)} tasks (page {page}, limit {limit})")
        
        return task_responses, total_count, total_pages
    
    def get_task_by_id(self, task_id: int) -> TaskResponse:
        """
        Get task by ID
        
        Args:
            task_id: Task ID
            
        Returns:
            Task response
            
        Raises:
            TaskNotFoundError: If task not found
        """
        task = self.repository.find_by_id('tasks', task_id)
        if not task:
            logger.error(f"Task with id {task_id} not found")
            raise TaskNotFoundError(task_id)
        
        return self._record_to_response(task)
    
    def update_task(self, task_id: int, update_data: TaskUpdate) -> TaskResponse:
        """
        Fully update a task
        
        Args:
            task_id: Task ID
            update_data: Update data (all fields required)
            
        Returns:
            Updated task response
            
        Raises:
            TaskNotFoundError: If task not found
        """
        task = self.repository.find_by_id('tasks', task_id)
        if not task:
            logger.error(f"Task with id {task_id} not found")
            raise TaskNotFoundError(task_id)
        
        # Prepare updates
        updates = {
            'updated_at': self._get_current_timestamp(),
        }
        
        if update_data.title is not None:
            updates['title'] = update_data.title
        if update_data.description is not None:
            updates['description'] = update_data.description
        if update_data.status is not None:
            updates['status'] = update_data.status.value
        if update_data.priority is not None:
            updates['priority'] = update_data.priority.value
        
        # Update in repository
        updated_task = self.repository.update('tasks', task_id, updates)
        
        logger.info(f"Task with id {task_id} updated")
        
        return self._record_to_response(updated_task)
    
    def partial_update_task(self, task_id: int, patch_data: TaskPatch) -> TaskResponse:
        """
        Partially update a task (PATCH)
        
        Args:
            task_id: Task ID
            patch_data: Partial update data
            
        Returns:
            Updated task response
            
        Raises:
            TaskNotFoundError: If task not found
        """
        # Same logic as UPDATE since both use optional fields
        task = self.repository.find_by_id('tasks', task_id)
        if not task:
            logger.error(f"Task with id {task_id} not found")
            raise TaskNotFoundError(task_id)
        
        # Prepare updates - only update provided fields
        updates = {
            'updated_at': self._get_current_timestamp(),
        }
        
        if patch_data.title is not None:
            updates['title'] = patch_data.title
        if patch_data.description is not None:
            updates['description'] = patch_data.description
        if patch_data.status is not None:
            updates['status'] = patch_data.status.value
        if patch_data.priority is not None:
            updates['priority'] = patch_data.priority.value
        
        # Update in repository
        updated_task = self.repository.update('tasks', task_id, updates)
        
        logger.info(f"Task with id {task_id} partially updated")
        
        return self._record_to_response(updated_task)
    
    def delete_task(self, task_id: int) -> dict:
        """
        Delete task by ID
        
        Args:
            task_id: Task ID
            
        Returns:
            Deletion status
            
        Raises:
            TaskNotFoundError: If task not found
        """
        task = self.repository.find_by_id('tasks', task_id)
        if not task:
            logger.error(f"Task with id {task_id} not found")
            raise TaskNotFoundError(task_id)
        
        self.repository.delete('tasks', task_id)
        logger.info(f"Task with id {task_id} deleted")
        
        return {'message': f"Task with id {task_id} has been deleted"}
    
    @staticmethod
    def _record_to_response(record: dict) -> TaskResponse:
        """Convert task record to response model"""
        return TaskResponse(
            id=record['id'],
            title=record['title'],
            description=record['description'],
            status=TaskStatus(record['status']),
            priority=TaskPriority(record['priority']),
            owner=record['owner'],
            created_at=record['created_at'],
            updated_at=record['updated_at'],
        )
    
    @staticmethod
    def _get_current_timestamp() -> str:
        """Get current timestamp in ISO format"""
        from datetime import datetime
        return datetime.now().isoformat()
