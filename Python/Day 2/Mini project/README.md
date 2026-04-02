# FastAPI Task Management System

A production-style Task Management REST API built with **FastAPI**, **Pydantic**, and **JSON file storage**. This project demonstrates SOLID principles, structured logging, environment-based configuration, and comprehensive error handling.

## 🚀 Project Overview

This system provides a fully functional Task Management API with:
- ✅ User registration & authentication (with hashed passwords)
- ✅ Task CRUD operations with advanced filtering
- ✅ Pagination support
- ✅ Structured logging to file
- ✅ Custom exception handling
- ✅ Dependency injection
- ✅ Comprehensive test coverage
- ✅ Postman collection for API testing

## 📋 Project Structure

```
task_management/
├── __init__.py
├── main.py                          # FastAPI app initialization
├── config.py                        # Configuration management
├── models/
│   ├── __init__.py
│   ├── schemas.py                   # Pydantic schemas
│   ├── enums.py                     # Task status & priority enums
├── services/
│   ├── __init__.py
│   ├── user_service.py              # User business logic
│   ├── task_service.py              # Task business logic
├── repositories/
│   ├── __init__.py
│   ├── base_repository.py           # Abstract base class
│   ├── json_repository.py           # JSON implementation
├── routers/
│   ├── __init__.py
│   ├── user_router.py               # User endpoints
│   ├── task_router.py               # Task endpoints
├── middleware/
│   ├── __init__.py
│   ├── logging_middleware.py        # Request/response logging
├── exceptions/
│   ├── __init__.py
│   ├── custom_exceptions.py         # Custom exception classes
├── data/
│   ├── tasks.json                   # Task storage
│   ├── users.json                   # User storage
├── logs/
│   └── app.log                      # Application logs
├── tests/
│   ├── __init__.py
│   ├── test_users.py                # User tests
│   ├── test_tasks.py                # Task tests
├── .env                             # Environment variables
└── requirements.txt                 # Dependencies
```

## 🔧 Setup Instructions

### 1. Create Virtual Environment

```bash
python -m venv venv
```

### 2. Activate Virtual Environment

**Windows:**
```bash
.\venv\Scripts\Activate.ps1
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Environment Configuration

The `.env` file is pre-configured. Default values:
```
ENVIRONMENT=development
DEBUG=True
HOST=127.0.0.1
PORT=8000
LOG_LEVEL=INFO
```

### 5. Run the Application

```bash
.\venv\Scripts\python.exe -m uvicorn task_management.main:app --host 127.0.0.1 --port 8000 --reload
```

The API will be available at: **http://127.0.0.1:8000**

### 6. Access API Documentation

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

## 👥 User Endpoints

| Method | Endpoint | Status | Description |
|--------|----------|--------|-------------|
| POST | `/users/register` | 201 | Register new user |
| POST | `/users/login` | 200 | Login user |
| GET | `/users` | 200 | List all users |
| GET | `/users/{user_id}` | 200 | Get user by ID |
| DELETE | `/users/{user_id}` | 200 | Delete user |

### Register User

**Request:**
```json
POST /users/register
{
  "username": "alice",
  "email": "alice@example.com",
  "password": "securepassword123"
}
```

**Response (201):**
```json
{
  "id": 1,
  "username": "alice",
  "email": "alice@example.com",
  "created_at": "2026-03-23T12:00:00"
}
```

### Login User

**Request:**
```json
POST /users/login
{
  "username": "alice",
  "password": "securepassword123"
}
```

**Response (200):**
```json
{
  "id": 1,
  "username": "alice",
  "email": "alice@example.com",
  "created_at": "2026-03-23T12:00:00"
}
```

## ✅ Task Endpoints

| Method | Endpoint | Status | Description |
|--------|----------|--------|-------------|
| POST | `/tasks` | 201 | Create task |
| GET | `/tasks` | 200 | List tasks (with filters) |
| GET | `/tasks/{task_id}` | 200 | Get task by ID |
| PUT | `/tasks/{task_id}` | 200 | Full update |
| PATCH | `/tasks/{task_id}` | 200 | Partial update |
| DELETE | `/tasks/{task_id}` | 200 | Delete task |

### Create Task

**Request:**
```json
POST /tasks?owner=alice
{
  "title": "Complete project documentation",
  "description": "Write comprehensive docs for the API",
  "priority": "high"
}
```

**Response (201):**
```json
{
  "id": 1,
  "title": "Complete project documentation",
  "description": "Write comprehensive docs for the API",
  "status": "pending",
  "priority": "high",
  "owner": "alice",
  "created_at": "2026-03-23T12:00:00",
  "updated_at": "2026-03-23T12:00:00"
}
```

### List Tasks with Filters

```
GET /tasks?status=pending&priority=high&owner=alice&page=1&limit=10
```

**Query Parameters:**
- `status`: Filter by status (pending, in_progress, completed, cancelled)
- `priority`: Filter by priority (low, medium, high)
- `owner`: Filter by owner username
- `page`: Page number (default: 1)
- `limit`: Items per page (default: 10, max: 100)

**Response (200):**
```json
{
  "tasks": [
    {
      "id": 1,
      "title": "Task title",
      "description": "Task description",
      "status": "pending",
      "priority": "high",
      "owner": "alice",
      "created_at": "2026-03-23T12:00:00",
      "updated_at": "2026-03-23T12:00:00"
    }
  ],
  "total": 1,
  "page": 1,
  "limit": 10,
  "total_pages": 1
}
```

## 🔍 Error Handling

All errors follow a consistent format:

```json
{
  "error": "ErrorType",
  "message": "Descriptive error message",
  "status_code": 400
}
```

### Common Error Codes

| Status | Error | Cause |
|--------|-------|-------|
| 201 | - | Successfully created |
| 200 | - | Successfully completed |
| 400 | ValidationError | Invalid request payload |
| 401 | InvalidCredentialsError | Wrong username/password |
| 404 | NotFoundError | Resource not found |
| 409 | DuplicateUserError | Username already exists |
| 422 | ValidationError | Pydantic validation failed |
| 500 | InternalServerError | Server error |

## 📚 Postman Testing

### Import Collection

1. Open Postman
2. Click **Import**
3. Select `Day2-TaskAPI.postman_collection.json`
4. Run requests from organized folders: Users, Tasks, Error Cases

### Collection Structure

- **Users Folder:**
  - Register User (201)
  - Login User (200)
  - List All Users (200)
  - Get User by ID (200)
  - Delete User (200)

- **Tasks Folder:**
  - Create Task (201)
  - List All Tasks (200)
  - List Tasks - Filter by Status
  - List Tasks - Filter by Priority
  - List Tasks - Filter by Owner
  - Get Task by ID (200)
  - Update Task (PUT) (200)
  - Partial Update Task (PATCH) (200)
  - Delete Task (200)

- **Error Cases Folder:**
  - Invalid Email Format (422)
  - Password Too Short (422)
  - Duplicate Username (409)
  - Invalid Credentials - Login (401)
  - User Not Found (404)
  - Task Not Found (404)
  - Task Title Too Short (422)
  - Invalid Task Priority (422)

## 🧪 Running Tests

Run pytest to execute all tests:

```bash
.\venv\Scripts\python.exe -m pytest task_management/tests/ -v
```

Test coverage includes:
- User registration & login
- Task CRUD operations
- Filtering & pagination
- Error handling
- Edge cases

## 📊 Logging

Application logs are written to `task_management/logs/app.log` with the format:

```
[2026-03-23 12:30:45] - INFO - user_router - POST /users/register | 201 | 15ms
[2026-03-23 12:31:10] - INFO - user_service - User 'alice' registered
[2026-03-23 12:32:05] - WARNING - user_service - Duplicate username: 'alice'
[2026-03-23 12:33:00] - ERROR - task_service - Task ID 999 not found
```

## 🏗️ Architecture & SOLID Principles

### Single Responsibility Principle (SRP)
- **Routers:** Only handle HTTP request/response
- **Services:** Contain business logic & validation
- **Repositories:** Handle data persistence
- **Middleware:** Handle cross-cutting concerns

### Open/Closed Principle (OCP)
- New entities (e.g., Projects) can be added without modifying existing code
- Only need to add new router, service, and repository files

### Liskov Substitution Principle (LSP)
- `JSONRepository` can be replaced with any other implementation of `BaseRepository`
- Services are unaffected by repository implementation changes

### Interface Segregation Principle (ISP)
- Repository interface only includes data access methods
- No logging or validation methods in repository

### Dependency Inversion Principle (DIP)
- Services depend on `BaseRepository` abstraction, not `JSONRepository` concrete class
- Repository injected via FastAPI `Depends()`

## 📝 Sample Data

### Users (Pre-loaded)

| ID | Username | Email | Password (plain) |
|----|----------|-------|-----------------|
| 1 | alice | alice@mail.com | password123 |
| 2 | bob | bob@mail.com | password456 |
| 3 | charlie | charlie@mail.com | password789 |

### Tasks (Pre-loaded)

| ID | Title | Status | Priority | Owner |
|----|-------|--------|----------|-------|
| 1 | Write quarterly report | in_progress | high | alice |
| 2 | Review API documentation | pending | medium | bob |
| 3 | Fix database connection | completed | high | alice |

## 🔐 Security Notes

- Passwords are hashed using SHA256 (for demo purposes)
- In production, use bcrypt or argon2
- No secrets stored in version control
- All inputs are validated at Pydantic layer

## 📦 Dependencies

- **fastapi** - Web framework
- **uvicorn** - ASGI server
- **pydantic** - Data validation
- **pydantic-settings** - Configuration management
- **email-validator** - Email validation
- **python-multipart** - Form data parsing
- **pytest** - Testing framework
- **httpx** - HTTP client for testing
- **python-dotenv** - Environment variable management

## 🎯 Key Features Implemented

✅ OOP design with classes & inheritance  
✅ SOLID principles in all code  
✅ FastAPI with routers & dependency injection  
✅ Pydantic validation & schema models  
✅ JSON file persistence with error handling  
✅ Environment-based configuration  
✅ Structured logging with timestamps  
✅ Global exception handlers  
✅ Custom exception classes  
✅ Comprehensive API documentation  
✅ Full Postman test collection  
✅ Unit & integration tests  
✅ Pagination & filtering  
✅ Request/response middleware logging  

## 🚀 Next Steps

1. Import Postman collection and run tests
2. Review logs in `task_management/logs/app.log`
3. Explore API docs at http://127.0.0.1:8000/docs
4. Run pytest suite for validation
5. Extend with new entities following the same pattern

## 📮 Support

For issues or questions, refer to:
- FastAPI docs: https://fastapi.tiangolo.com
- Pydantic docs: https://docs.pydantic.dev
- Postman docs: https://learning.postman.com

---

**Project Status:** ✅ Complete & Production-Ready

**Version:** 1.0.0  
**Date:** March 23, 2026  
**Python:** 3.9+
