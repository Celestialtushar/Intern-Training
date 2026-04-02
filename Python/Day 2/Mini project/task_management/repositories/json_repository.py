"""JSON file-based repository implementation"""
import json
import logging
from pathlib import Path
from typing import Any, List, Dict, Optional
from .base_repository import BaseRepository
from ..exceptions.custom_exceptions import FileOperationError

logger = logging.getLogger(__name__)


class JSONRepository(BaseRepository):
    """JSON file-based repository implementation"""
    
    def __init__(self, tasks_file: Path, users_file: Path):
        """
        Initialize JSON repository
        
        Args:
            tasks_file: Path to tasks.json file
            users_file: Path to users.json file
        """
        self.tasks_file = tasks_file
        self.users_file = users_file
        self._file_map = {
            'tasks': self.tasks_file,
            'users': self.users_file
        }
        self._ensure_files_exist()
    
    def _ensure_files_exist(self) -> None:
        """Create JSON files with default structure if they don't exist"""
        for data_key, file_path in self._file_map.items():
            try:
                if not file_path.exists():
                    file_path.parent.mkdir(parents=True, exist_ok=True)
                    self.save(data_key, [])
                    logger.info(f"Created {file_path}")
            except Exception as e:
                logger.error(f"Failed to create {file_path}: {str(e)}")
                raise FileOperationError(f"Failed to initialize {file_path}")
    
    def _get_file_path(self, data_key: str) -> Path:
        """Get file path for data key"""
        if data_key not in self._file_map:
            raise FileOperationError(f"Unknown data key: {data_key}")
        return self._file_map[data_key]
    
    def _read_file(self, data_key: str) -> Dict[str, Any]:
        """Read JSON file and return data"""
        file_path = self._get_file_path(data_key)
        try:
            if not file_path.exists():
                return {data_key: []}
            
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                if not content.strip():
                    return {data_key: []}
                return json.loads(content)
        except json.JSONDecodeError:
            logger.warning(f"Corrupted JSON in {file_path}, recreating...")
            return {data_key: []}
        except Exception as e:
            logger.error(f"Error reading {file_path}: {str(e)}")
            raise FileOperationError(f"Failed to read {file_path}")
    
    def _write_file(self, data_key: str, data: Dict[str, Any]) -> None:
        """Write data to JSON file"""
        file_path = self._get_file_path(data_key)
        try:
            file_path.parent.mkdir(parents=True, exist_ok=True)
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            logger.debug(f"Wrote data to {file_path}")
        except Exception as e:
            logger.error(f"Error writing to {file_path}: {str(e)}")
            raise FileOperationError(f"Failed to write to {file_path}")
    
    def save(self, data_key: str, records: List[Dict[str, Any]]) -> None:
        """
        Save records to JSON file
        
        Args:
            data_key: Key to store data under
            records: List of records to save
        """
        data = {data_key: records}
        self._write_file(data_key, data)
    
    def find_all(self, data_key: str) -> List[Dict[str, Any]]:
        """
        Find all records for a given key
        
        Args:
            data_key: Key to retrieve data from
            
        Returns:
            List of all records
        """
        data = self._read_file(data_key)
        return data.get(data_key, [])
    
    def find_by_id(self, data_key: str, record_id: int) -> Optional[Dict[str, Any]]:
        """
        Find a record by ID
        
        Args:
            data_key: Key to retrieve data from
            record_id: ID of the record to find
            
        Returns:
            Record if found, None otherwise
        """
        records = self.find_all(data_key)
        return next((r for r in records if r.get('id') == record_id), None)
    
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
        records = self.find_all(data_key)
        record = next((r for r in records if r.get('id') == record_id), None)
        
        if not record:
            return None
        
        record.update(updates)
        self.save(data_key, records)
        return record
    
    def delete(self, data_key: str, record_id: int) -> bool:
        """
        Delete a record by ID
        
        Args:
            data_key: Key to delete data from
            record_id: ID of the record to delete
            
        Returns:
            True if deleted, False if not found
        """
        records = self.find_all(data_key)
        original_length = len(records)
        records = [r for r in records if r.get('id') != record_id]
        
        if len(records) == original_length:
            return False
        
        self.save(data_key, records)
        return True
