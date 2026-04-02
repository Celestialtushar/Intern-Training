# Database Upgrade Guide - Day 2 to Day 3

## Overview
This guide documents the migration from JSON file storage to SQLAlchemy/PostgreSQL database storage for the Task Management API.

## New Files Added

### 1. `task_management/database.py`
- SQLAlchemy engine setup with connection pooling
- SessionLocal factory for dependency injection  
- Base declarative class for models
- `get_db()` dependency for FastAPI routes
- Database initialization functions

### 2. `task_management/models/db_models.py`
- SQLAlchemy ORM models: `User` and `Task`
- Relationships between User and Task
- `to_dict()` method for response serialization
- Matches Pydantic schemas structure

### 3. `task_management/repositories/sqlalchemy_repository.py`
- Implements `BaseRepository` interface (same as `json_repository`)
- Uses SQLAlchemy ORM for all database operations
- Supports both direct lookup methods and filtered queries
- Fully compatible with existing service layer

### 4. `alembic/` directory structure
- `env.py` - Alembic environment configuration
- `script.py.mako` - Migration template
- `versions/001_initial_schema.py` - Initial migration with User and Task tables
- `versions/__init__.py` - Package marker

### 5. `alembic.ini`
- Alembic configuration file
- Database connection settings
- Logging configuration

## Updated Files

### 1. `task_management/config.py`
- Added `DATABASE_URL` setting
- Added `NOTIFICATIONS_LOG_FILE` setting

### 2. `task_management/main.py`
- Added database import and initialization
- Updated startup event to call `init_db()`
- Changed description to reflect database storage

### 3. `task_management/routers/task_router.py`
- Added `BackgroundTasks` import
- Updated imports to use `SQLAlchemyRepository`
- Added `log_task_notification()` background task function
- Updated `get_repository()` and `get_task_service()` to use database
- Updated `create_task()` endpoint to add background task

### 4. `task_management/routers/user_router.py`
- Updated imports to use `SQLAlchemyRepository` and `get_db`
- Updated `get_repository()` and `get_user_service()` to use database

### 5. `requirements.txt`
- Added pinned versions for all dependencies
- Added SQLAlchemy==2.0.23
- Added psycopg2-binary==2.9.9
- Added alembic==1.13.1

### 6. `.env`
- Added `DATABASE_URL` configuration

## Database Schema

### Users Table
```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(30) UNIQUE NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

### Tasks Table
```sql
CREATE TABLE tasks (
    id SERIAL PRIMARY KEY,
    title VARCHAR(100) NOT NULL,
    description TEXT,
    status ENUM('pending', 'in_progress', 'completed', 'cancelled') DEFAULT 'pending',
    priority ENUM('low', 'medium', 'high') DEFAULT 'medium',
    owner VARCHAR(30) NOT NULL REFERENCES users(username),
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

## Background Tasks

### Task Notification Logging
- **Location**: `task_router.py` - `log_task_notification()`
- **Trigger**: When a task is created via POST `/tasks`
- **Output**: Written to `task_management/notifications.log`
- **Format**: `[TIMESTAMP] Task '<title>' created by <owner> — notification sent`

## Installation & Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Database
Update `.env` with your PostgreSQL credentials:
```
DATABASE_URL=postgresql://user:password@localhost:5432/taskdb
```

### 3. Apply Migrations
```bash
# Run migrations
alembic upgrade head

# Or create new migration after schema changes
alembic revision --autogenerate -m "Description of changes"
alembic upgrade head
```

### 4. Run Application
```bash
uvicorn task_management.main:app --reload
```

## Dependency Inversion Principle

The architecture maintains proper DIP:
- Services depend on `BaseRepository` abstract interface
- Both `json_repository.JSONRepository` and `sqlalchemy_repository.SQLAlchemyRepository` implement this interface
- Can swap repositories without changing service or router code

### Example - Swapping Repositories
To revert to JSON storage:
1. Change imports in routers back to `JSONRepository`
2. Update `get_repository()` functions to return `JSONRepository` instance
3. No service code changes needed!

## Testing

### Running Tests
```bash
pytest task_management/tests/ -v
```

### Test Fixtures
Tests should setup database fixtures using `@pytest.fixture`:
- Create fresh database for each test
- Use test database URL from environment
- Cleanup after tests

## Logging

### Application Logs
- Location: `task_management/logs/app.log`
- Format: `[timestamp] - LEVEL - logger_name - message`
- Rotating handler: 10MB per file, 5 backups

### Notification Logs
- Location: `task_management/notifications.log`
- Usage: Background task logging for created tasks
- Format: `[timestamp] Task '<title>' created by <owner> — notification sent`

## Notes

- Connection pooling: 5 connections with pre-ping health checks
- Database IDs are auto-incremented by PostgreSQL
- Services still use manual ID generation compatible with database
- DateTime fields automatically set to UTC
- Enum values stored as PostgreSQL native enums
