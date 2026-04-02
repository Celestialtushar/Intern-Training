"""SQLAlchemy repository implementation - uses database instead of JSON"""
from typing import Any, List, Dict, Optional
from sqlalchemy.orm import Session
from sqlalchemy import and_
from .base_repository import BaseRepository
from ..models.db_models import User, Task
from ..models.enums import TaskStatus, TaskPriority


class SQLAlchemyRepository(BaseRepository):
    """
    Repository implementation using SQLAlchemy ORM
    
    Implements the same BaseRepository interface as JSONRepository,
    following the Dependency Inversion Principle.
    """
    
    def __init__(self, db: Session):
        """
        Initialize repository with database session
        
        Args:
            db: SQLAlchemy Session instance
        """
        self.db = db
    
    def save(self, data_key: str, records: List[Dict[str, Any]]) -> None:
        """
        Save records to database (insert or update)
        
        Args:
            data_key: Key identifying record type ('tasks', 'users')
            records: List of records to save
        """
        if data_key == 'users':
            for record in records:
                # Check if user exists
                existing = self.db.query(User).filter(User.id == record.get('id')).first()
                if existing:
                    # Update existing user
                    for key, value in record.items():
                        if hasattr(existing, key):
                            setattr(existing, key, value)
                else:
                    # Insert new user
                    user = User(**record)
                    self.db.add(user)
        elif data_key == 'tasks':
            for record in records:
                # Check if task exists
                existing = self.db.query(Task).filter(Task.id == record.get('id')).first()
                if existing:
                    # Update existing task
                    for key, value in record.items():
                        if hasattr(existing, key) and key != 'id':
                            setattr(existing, key, value)
                else:
                    # Insert new task
                    task = Task(**record)
                    self.db.add(task)
        self.db.commit()
    
    def find_all(self, data_key: str) -> List[Dict[str, Any]]:
        """
        Find all records of a given type
        
        Args:
            data_key: Key identifying record type ('tasks', 'users')
            
        Returns:
            List of records as dictionaries
        """
        if data_key == 'users':
            users = self.db.query(User).all()
            return [
                {
                    'id': u.id,
                    'username': u.username,
                    'email': u.email,
                    'password': u.password,
                    'created_at': u.created_at.isoformat(),
                }
                for u in users
            ]
        elif data_key == 'tasks':
            tasks = self.db.query(Task).all()
            return [task.to_dict() for task in tasks]
        return []
    
    def find_by_id(self, data_key: str, record_id: int) -> Optional[Dict[str, Any]]:
        """
        Find a record by ID
        
        Args:
            data_key: Key identifying record type ('tasks', 'users')
            record_id: ID of the record to find
            
        Returns:
            Record as dictionary if found, None otherwise
        """
        if data_key == 'users':
            user = self.db.query(User).filter(User.id == record_id).first()
            if user:
                return {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email,
                    'password': user.password,
                    'created_at': user.created_at.isoformat(),
                }
        elif data_key == 'tasks':
            task = self.db.query(Task).filter(Task.id == record_id).first()
            if task:
                return task.to_dict()
        return None
    
    def find_by_username(self, username: str) -> Optional[Dict[str, Any]]:
        """
        Find a user by username
        
        Args:
            username: Username to search for
            
        Returns:
            User record as dictionary if found, None otherwise
        """
        user = self.db.query(User).filter(User.username == username).first()
        if user:
            return {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'password': user.password,
                'created_at': user.created_at.isoformat(),
            }
        return None
    
    def update(self, data_key: str, record_id: int, updates: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Update a record by ID
        
        Args:
            data_key: Key identifying record type ('tasks', 'users')
            record_id: ID of the record to update
            updates: Dictionary of fields to update
            
        Returns:
            Updated record as dictionary if found, None otherwise
        """
        if data_key == 'users':
            user = self.db.query(User).filter(User.id == record_id).first()
            if user:
                for key, value in updates.items():
                    if hasattr(user, key):
                        setattr(user, key, value)
                self.db.commit()
                return {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email,
                    'password': user.password,
                    'created_at': user.created_at.isoformat(),
                }
        elif data_key == 'tasks':
            task = self.db.query(Task).filter(Task.id == record_id).first()
            if task:
                for key, value in updates.items():
                    if hasattr(task, key):
                        setattr(task, key, value)
                self.db.commit()
                return task.to_dict()
        return None
    
    def delete(self, data_key: str, record_id: int) -> bool:
        """
        Delete a record by ID
        
        Args:
            data_key: Key identifying record type ('tasks', 'users')
            record_id: ID of the record to delete
            
        Returns:
            True if deleted, False if not found
        """
        if data_key == 'users':
            user = self.db.query(User).filter(User.id == record_id).first()
            if user:
                self.db.delete(user)
                self.db.commit()
                return True
        elif data_key == 'tasks':
            task = self.db.query(Task).filter(Task.id == record_id).first()
            if task:
                self.db.delete(task)
                self.db.commit()
                return True
        return False
    
    def find_task_by_owner(self, owner: str) -> List[Dict[str, Any]]:
        """
        Find all tasks by owner username
        
        Args:
            owner: Username of the owner
            
        Returns:
            List of task records as dictionaries
        """
        tasks = self.db.query(Task).filter(Task.owner == owner).all()
        return [task.to_dict() for task in tasks]
    
    def find_tasks_by_status(self, status: TaskStatus) -> List[Dict[str, Any]]:
        """
        Find all tasks by status
        
        Args:
            status: TaskStatus enum value
            
        Returns:
            List of task records as dictionaries
        """
        tasks = self.db.query(Task).filter(Task.status == status).all()
        return [task.to_dict() for task in tasks]
    
    def find_tasks_by_priority(self, priority: TaskPriority) -> List[Dict[str, Any]]:
        """
        Find all tasks by priority
        
        Args:
            priority: TaskPriority enum value
            
        Returns:
            List of task records as dictionaries
        """
        tasks = self.db.query(Task).filter(Task.priority == priority).all()
        return [task.to_dict() for task in tasks]
    
    def find_tasks_filtered(
        self,
        status: Optional[TaskStatus] = None,
        priority: Optional[TaskPriority] = None,
        owner: Optional[str] = None,
    ) -> List[Dict[str, Any]]:
        """
        Find tasks with combined filters
        
        Args:
            status: Optional TaskStatus filter
            priority: Optional TaskPriority filter
            owner: Optional owner username filter
            
        Returns:
            List of filtered task records as dictionaries
        """
        query = self.db.query(Task)
        
        filters = []
        if status:
            filters.append(Task.status == status)
        if priority:
            filters.append(Task.priority == priority)
        if owner:
            filters.append(Task.owner == owner)
        
        if filters:
            query = query.filter(and_(*filters))
        
        tasks = query.all()
        return [task.to_dict() for task in tasks]
