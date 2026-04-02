"""Base repository interface - DIP (Dependency Inversion Principle)"""
from abc import ABC, abstractmethod
from typing import Any, List, Dict, Optional


class BaseRepository(ABC):
    """Abstract base class for data repositories"""
    
    @abstractmethod
    def save(self, data_key: str, records: List[Dict[str, Any]]) -> None:
        """
        Save records to storage
        
        Args:
            data_key: Key to store data under (e.g., 'tasks', 'users')
            records: List of records to save
        """
        pass
    
    @abstractmethod
    def find_all(self, data_key: str) -> List[Dict[str, Any]]:
        """
        Find all records for a given key
        
        Args:
            data_key: Key to retrieve data from
            
        Returns:
            List of all records
        """
        pass
    
    @abstractmethod
    def find_by_id(self, data_key: str, record_id: int) -> Optional[Dict[str, Any]]:
        """
        Find a record by ID
        
        Args:
            data_key: Key to retrieve data from
            record_id: ID of the record to find
            
        Returns:
            Record if found, None otherwise
        """
        pass
    
    @abstractmethod
    def update(self, data_key: str, record_id: int, updates: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Update a record by ID
        
        Args:
            data_key: Key to update data for
            record_id: ID of the record to update
            updates: Dictionary of fields to update
            
        Returns:
            Updated record if found, None otherwise
        """
        pass
    
    @abstractmethod
    def delete(self, data_key: str, record_id: int) -> bool:
        """
        Delete a record by ID
        
        Args:
            data_key: Key to delete data from
            record_id: ID of the record to delete
            
        Returns:
            True if deleted, False if not found
        """
        pass
