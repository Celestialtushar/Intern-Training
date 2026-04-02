# Day 3: Database Integration with SQLAlchemy

## Project Overview

This is an upgraded version of the Day 2 Task Management API, now with **SQLAlchemy ORM** and **PostgreSQL database** support instead of JSON file storage.

### Key Improvements
✅ Persistent data storage in PostgreSQL  
✅ Database connection pooling (5 connections)  
✅ Alembic database migrations  
✅ Background task notifications  
✅ Maintains DIP - can still swap to JSON storage without code changes  

---

## Quick Start (5 minutes)

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Update .env with Your Database
```bash
# Edit .env
DATABASE_URL=postgresql://user:password@localhost:5432/taskdb
```

### 3. Apply Database Migrations
```bash
alembic upgrade head
```

### 4. Run the Application
```bash
uvicorn task_management.main:app --reload
```

### 5. Test It
```bash
# Create a task (background notification logged automatically)
curl -X POST "http://localhost:8000/tasks?owner=testuser" \
  -H "Content-Type: application/json" \
  -d '{"title": "My First Task", "priority": "high"}'

# View the notification log
cat task_management/notifications.log
```

---

## Project Structure

```
task_management/
├── database.py ........................ SQLAlchemy setup (NEW)
├── models/
│   ├── db_models.py .................. SQLAlchemy models (NEW)
│   ├── schemas.py .................... Pydantic schemas
│   └── enums.py ...................... Enum definitions
├── repositories/
│   ├── sqlalchemy_repository.py ....... Database repo (NEW)
│   ├── base_repository.py ............ Interface
│   └── json_repository.py ............ Legacy (kept for reference)
├── routers/
│   ├── task_router.py ................ Updated with BackgroundTasks
│   └── user_router.py ................ Updated for database
├── services/
│   ├── task_service.py ............... Unchanged - works with both repos
│   └── user_service.py ............... Unchanged - works with both repos
└── ... (other files)

alembic/ ............................. Database migrations (NEW)
├── env.py
├── versions/
│   └── 001_initial_schema.py
└── alembic.ini

.env ................................ Configuration (UPDATED)
requirements.txt ..................... Pinned versions (UPDATED)
```

---

## Core Features

### 1. Database Layer (database.py)
- **SQLAlchemy engine** with connection pooling
- **Pool configuration**: 5 connections, health checks enabled
- **SessionLocal factory** for dependency injection
- **Database initialization** on application startup

```python
from task_management.database import SessionLocal, get_db

# Use in routes
@app.get("/items")
def get_items(db: Session = Depends(get_db)):
    return db.query(Item).all()
```

### 2. SQLAlchemy Models (db_models.py)
- **User model** - username, email, password, created_at
- **Task model** - title, description, status, priority, owner, timestamps
- **Relationships** - User has many Tasks (cascade delete)
- **Enums** - Native PostgreSQL enum types

### 3. Repository Pattern (sqlalchemy_repository.py)
Implements the **BaseRepository interface** - same as JSON repository:

```python
repository.save('tasks', records)          # Bulk insert/update
repository.find_all('tasks')               # Get all tasks
repository.find_by_id('tasks', task_id)    # Get single task
repository.update('tasks', task_id, data)  # Update task
repository.delete('tasks', task_id)        # Delete task
```

### 4. Background Tasks
When you create a task, a notification is logged asynchronously:

```python
@router.post("/tasks")
async def create_task(
    task_data: TaskCreate,
    background_tasks: BackgroundTasks,
    ...
):
    task = service.create_task(task_data, owner)
    background_tasks.add_task(log_task_notification, task.title, owner)
    return task
```

Output to `task_management/notifications.log`:
```
[2024-01-15 10:15:55] Task 'Complete project' created by johndoe — notification sent
```

---

## API Endpoints

All endpoints work the same as Day 2:

### Users
- `POST /users/register` - Register new user
- `POST /users/login` - Login user  
- `GET /users` - List all users
- `GET /users/{id}` - Get user by ID
- `DELETE /users/{id}` - Delete user

### Tasks
- `POST /tasks` - Create task (triggers background notification)
- `GET /tasks` - List tasks with filters (status, priority, owner, page, limit)
- `GET /tasks/{id}` - Get task by ID
- `PUT /tasks/{id}` - Full task update
- `PATCH /tasks/{id}` - Partial task update
- `DELETE /tasks/{id}` - Delete task

### Health
- `GET /health` - Health check

---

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
    status ENUM('pending','in_progress','completed','cancelled') DEFAULT 'pending',
    priority ENUM('low','medium','high') DEFAULT 'medium',
    owner VARCHAR(30) NOT NULL REFERENCES users(username),
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

---

## Database Migrations with Alembic

### View Current Version
```bash
alembic current
```

### Apply All Pending Migrations
```bash
alembic upgrade head
```

### Create New Migration (after model changes)
```bash
alembic revision --autogenerate -m "Add email verification"
alembic upgrade head
```

### Downgrade
```bash
alembic downgrade -1
```

---

## Logging

### Application Logs
Location: `task_management/logs/app.log`

```
[2024-01-15 10:15:32] - INFO - task_management.main - Starting Task Management API v1.0.0
[2024-01-15 10:15:32] - INFO - task_management.main - Database initialized successfully
[2024-01-15 10:15:55] - INFO - task_management.services.task_service - Task 'Test' created by 'user1'
```

### Notification Logs  
Location: `task_management/notifications.log`

```
[2024-01-15 10:15:55] Task 'Complete project' created by johndoe — notification sent
[2024-01-15 10:20:30] Task 'Review code' created by admin — notification sent
```

---

## Configuration

### Environment Variables (.env)
```
APP_NAME=Task Management API
DEBUG=False
HOST=127.0.0.1
PORT=8000
LOG_LEVEL=INFO
DATABASE_URL=postgresql://user:password@localhost:5432/taskdb
```

### Connection Pool Settings
Located in `task_management/database.py`:
- **pool_size=5** - Number of connections to keep in pool
- **pool_pre_ping=True** - Verify connection health before use
- **pool_recycle=3600** - Recycle connections every hour

---

## Dependency Inversion Principle

The architecture supports **DIP** - you can swap repositories without changing service code:

### Currently Using SQLAlchemy
```python
# In task_router.py
from task_management.repositories.sqlalchemy_repository import SQLAlchemyRepository
from task_management.database import get_db

def get_repository(db: Session = Depends(get_db)) -> SQLAlchemyRepository:
    return SQLAlchemyRepository(db)
```

### To Swap Back to JSON (No Service Changes!)
```python
# Just change routers imports to:
from task_management.repositories.json_repository import JSONRepository

def get_repository() -> JSONRepository:
    return JSONRepository(settings.TASKS_FILE, settings.USERS_FILE)

# Services remain unchanged - they work with both!
```

---

## Testing

### Example Test Setup
```python
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from task_management.database import Base
from task_management.repositories.sqlalchemy_repository import SQLAlchemyRepository

@pytest.fixture
def test_db():
    # Use SQLite for testing
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    Session = sessionmaker(bind=engine)
    return Session()

@pytest.fixture
def repository(test_db):
    return SQLAlchemyRepository(test_db)
```

### Run Tests
```bash
pytest task_management/tests/ -v
```

---

## Troubleshooting

### Issue: "psycopg2 ImportError"
**Solution:**
```bash
pip install psycopg2-binary==2.9.9
```

### Issue: "Can't connect to database"
**Check:**
1. PostgreSQL is running
2. DATABASE_URL is correct in .env
3. Credentials are valid
4. Port 5432 is open (or your custom port)

### Issue: "alembic command not found"
**Solution:**
```bash
pip install alembic==1.13.1
```

### Issue: "Table 'users' does not exist"
**Solution:**
```bash
alembic upgrade head
```

---

## File Guide

| File | Purpose | Status |
|------|---------|--------|
| `database.py` | SQLAlchemy setup | NEW |
| `models/db_models.py` | ORM models | NEW |
| `repositories/sqlalchemy_repository.py` | Database repo | NEW |
| `alembic/env.py` | Migration config | NEW |
| `alembic.ini` | Alembic settings | NEW |
| `main.py` | App setup | UPDATED |
| `config.py` | Configuration | UPDATED |
| `routers/task_router.py` | Task routes | UPDATED |
| `routers/user_router.py` | User routes | UPDATED |
| `requirements.txt` | Dependencies | UPDATED |
| `.env` | Environment config | UPDATED |
| Services | Business logic | UNCHANGED |
| Middleware | Logging | UNCHANGED |
| Exceptions | Error handling | UNCHANGED |

---

## Next Steps

1. **Install dependencies**: `pip install -r requirements.txt`
2. **Configure database**: Update DATABASE_URL in `.env`
3. **Run migrations**: `alembic upgrade head`
4. **Start application**: `uvicorn task_management.main:app --reload`
5. **Test API**: Use Postman or curl
6. **Check logs**: 
   - App logs: `tail task_management/logs/app.log`
   - Notification logs: `tail task_management/notifications.log`

---

## Additional Resources

- **DATABASE_UPGRADE.md** - Detailed upgrade documentation
- **SUBMISSION_CHECKLIST.md** - Requirements verification
- **IMPLEMENTATION_COMPLETE.md** - Implementation summary
- **QUICK_START.py** - Quick start verification script

---

**Status**: ✅ Ready for deployment  
**Last Updated**: March 30, 2024  
**Python Version**: 3.8+  
**Database**: PostgreSQL 12+
