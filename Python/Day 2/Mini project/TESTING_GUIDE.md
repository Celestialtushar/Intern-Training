# API Testing Guide

This guide provides step-by-step instructions for testing the Task Management API using Postman.

## Prerequisites

- Postman installed (https://www.postman.com/downloads/)
- API running on http://127.0.0.1:8000
- `Day2-TaskAPI.postman_collection.json` imported in Postman

## 1. Health Check

Start by verifying the API is running.

**Test:** GET /health
```
GET http://127.0.0.1:8000/health
```

**Expected Response (200):**
```json
{
  "status": "healthy",
  "app": "Task Management API",
  "version": "1.0.0"
}
```

---

## 2. User Registration Tests

### Test 2.1: Successful Registration

**Request:**
```
POST http://127.0.0.1:8000/users/register
Content-Type: application/json

{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "securepass123"
}
```

**Expected Status:** 201 Created

**Expected Response:**
```json
{
  "id": 4,
  "username": "john_doe",
  "email": "john@example.com",
  "created_at": "2026-03-23T12:00:00"
}
```

**Assertions:**
- ✓ Status code is 201
- ✓ Response contains id, username, email, created_at
- ✓ Response does NOT contain password field
- ✓ Username matches request
- ✓ Email matches request

### Test 2.2: Duplicate Username (409 Conflict)

**Request:**
```
POST http://127.0.0.1:8000/users/register
Content-Type: application/json

{
  "username": "alice",
  "email": "newemail@example.com",
  "password": "password123"
}
```

**Expected Status:** 409 Conflict

**Expected Response:**
```json
{
  "error": "DuplicateUserError",
  "message": "Username 'alice' already exists",
  "status_code": 409
}
```

**Assertions:**
- ✓ Status code is 409
- ✓ Error type is "DuplicateUserError"
- ✓ Message mentions the conflicting username

### Test 2.3: Invalid Email (422 Unprocessable Entity)

**Request:**
```
POST http://127.0.0.1:8000/users/register
Content-Type: application/json

{
  "username": "testuser",
  "email": "invalid-email-format",
  "password": "password123"
}
```

**Expected Status:** 422 Unprocessable Entity

**Expected Response:**
```json
{
  "detail": [
    {
      "type": "value_error",
      "loc": ["body", "email"],
      "msg": "Invalid email format",
      ...
    }
  ]
}
```

**Assertions:**
- ✓ Status code is 422
- ✓ Error message mentions email validation

### Test 2.4: Password Too Short (422 Unprocessable Entity)

**Request:**
```
POST http://127.0.0.1:8000/users/register
Content-Type: application/json

{
  "username": "testuser",
  "email": "test@example.com",
  "password": "short"
}
```

**Expected Status:** 422 Unprocessable Entity

**Assertions:**
- ✓ Status code is 422
- ✓ Error relates to password length

### Test 2.5: Username Too Short (422 Unprocessable Entity)

**Request:**
```
POST http://127.0.0.1:8000/users/register
Content-Type: application/json

{
  "username": "ab",
  "email": "test@example.com",
  "password": "password123"
}
```

**Expected Status:** 422 Unprocessable Entity

**Assertions:**
- ✓ Status code is 422
- ✓ Error relates to username minimum length (must be 3+)

---

## 3. User Login Tests

### Test 3.1: Successful Login

**Request:**
```
POST http://127.0.0.1:8000/users/login
Content-Type: application/json

{
  "username": "alice",
  "password": "password123"
}
```

**Expected Status:** 200 OK

**Expected Response:**
```json
{
  "id": 1,
  "username": "alice",
  "email": "alice@mail.com",
  "created_at": "2026-03-20T09:00:00"
}
```

**Assertions:**
- ✓ Status code is 200
- ✓ Username matches request
- ✓ Response includes user id and email

### Test 3.2: Invalid Credentials (401 Unauthorized)

**Request:**
```
POST http://127.0.0.1:8000/users/login
Content-Type: application/json

{
  "username": "alice",
  "password": "wrongpassword"
}
```

**Expected Status:** 401 Unauthorized

**Expected Response:**
```json
{
  "error": "InvalidCredentialsError",
  "message": "Invalid username or password",
  "status_code": 401
}
```

**Assertions:**
- ✓ Status code is 401
- ✓ Error type is "InvalidCredentialsError"

### Test 3.3: Non-existent User (401 Unauthorized)

**Request:**
```
POST http://127.0.0.1:8000/users/login
Content-Type: application/json

{
  "username": "nonexistent",
  "password": "password123"
}
```

**Expected Status:** 401 Unauthorized

**Assertions:**
- ✓ Status code is 401
- ✓ Error message indicates invalid credentials

---

## 4. User List Tests

### Test 4.1: List All Users

**Request:**
```
GET http://127.0.0.1:8000/users
```

**Expected Status:** 200 OK

**Expected Response:**
```json
{
  "users": [
    {
      "id": 1,
      "username": "alice",
      "email": "alice@mail.com",
      "created_at": "2026-03-20T09:00:00"
    },
    {
      "id": 2,
      "username": "bob",
      "email": "bob@mail.com",
      "created_at": "2026-03-20T10:30:00"
    }
  ],
  "total": 2
}
```

**Assertions:**
- ✓ Status code is 200
- ✓ Response includes users array
- ✓ Response includes total count
- ✓ Users don't include password field

### Test 4.2: Get User by ID

**Request:**
```
GET http://127.0.0.1:8000/users/1
```

**Expected Status:** 200 OK

**Expected Response:**
```json
{
  "id": 1,
  "username": "alice",
  "email": "alice@mail.com",
  "created_at": "2026-03-20T09:00:00"
}
```

**Assertions:**
- ✓ Status code is 200
- ✓ User ID matches request parameter
- ✓ All user fields present

### Test 4.3: User Not Found (404 Not Found)

**Request:**
```
GET http://127.0.0.1:8000/users/999
```

**Expected Status:** 404 Not Found

**Expected Response:**
```json
{
  "error": "UserNotFoundError",
  "message": "User with id 999 not found",
  "status_code": 404
}
```

**Assertions:**
- ✓ Status code is 404
- ✓ Error type is "UserNotFoundError"
- ✓ Message includes the requested user ID

---

## 5. Task Creation Tests

### Test 5.1: Successful Task Creation

**Request:**
```
POST http://127.0.0.1:8000/tasks?owner=alice
Content-Type: application/json

{
  "title": "Implement new feature",
  "description": "Add dark mode support",
  "priority": "high"
}
```

**Expected Status:** 201 Created

**Expected Response:**
```json
{
  "id": 4,
  "title": "Implement new feature",
  "description": "Add dark mode support",
  "status": "pending",
  "priority": "high",
  "owner": "alice",
  "created_at": "2026-03-23T12:00:00",
  "updated_at": "2026-03-23T12:00:00"
}
```

**Assertions:**
- ✓ Status code is 201
- ✓ New task has auto-generated ID
- ✓ Status defaults to "pending"
- ✓ Timestamps are in ISO format
- ✓ Owner matches query parameter

### Test 5.2: Task Without Description

**Request:**
```
POST http://127.0.0.1:8000/tasks?owner=bob
Content-Type: application/json

{
  "title": "Complete code review",
  "priority": "medium"
}
```

**Expected Status:** 201 Created

**Expected Response (description should be null):**
```json
{
  "id": 5,
  "title": "Complete code review",
  "description": null,
  "status": "pending",
  "priority": "medium",
  "owner": "bob",
  "created_at": "2026-03-23T12:00:00",
  "updated_at": "2026-03-23T12:00:00"
}
```

**Assertions:**
- ✓ Status code is 201
- ✓ Description is null when not provided
- ✓ Task created successfully

### Test 5.3: Default Priority

**Request:**
```
POST http://127.0.0.1:8000/tasks?owner=charlie
Content-Type: application/json

{
  "title": "Default priority task"
}
```

**Expected Status:** 201 Created

**Expected Response (priority should default to "medium"):**
```json
{
  "id": 6,
  "title": "Default priority task",
  "description": null,
  "status": "pending",
  "priority": "medium",
  ...
}
```

**Assertions:**
- ✓ Status code is 201
- ✓ Priority defaults to "medium"

### Test 5.4: Title Too Short (422 Unprocessable Entity)

**Request:**
```
POST http://127.0.0.1:8000/tasks?owner=alice
Content-Type: application/json

{
  "title": "ab",
  "priority": "high"
}
```

**Expected Status:** 422 Unprocessable Entity

**Assertions:**
- ✓ Status code is 422
- ✓ Error relates to title minimum length (3+ chars)

### Test 5.5: Invalid Priority (422 Unprocessable Entity)

**Request:**
```
POST http://127.0.0.1:8000/tasks?owner=alice
Content-Type: application/json

{
  "title": "Test task",
  "priority": "urgent"
}
```

**Expected Status:** 422 Unprocessable Entity

**Expected Response:**
```json
{
  "detail": [
    {
      "type": "enum",
      "loc": ["body", "priority"],
      "msg": "Input should be 'low', 'medium' or 'high'",
      ...
    }
  ]
}
```

**Assertions:**
- ✓ Status code is 422
- ✓ Error indicates invalid enum value
- ✓ Lists valid priority values

---

## 6. Task List Tests

### Test 6.1: List All Tasks

**Request:**
```
GET http://127.0.0.1:8000/tasks
```

**Expected Status:** 200 OK

**Expected Response:**
```json
{
  "tasks": [
    {
      "id": 1,
      "title": "Write quarterly report",
      ...
    }
  ],
  "total": 3,
  "page": 1,
  "limit": 10,
  "total_pages": 1
}
```

**Assertions:**
- ✓ Status code is 200
- ✓ Response includes tasks array
- ✓ Response includes pagination info (page, limit, total_pages, total)

### Test 6.2: Filter by Status

**Request:**
```
GET http://127.0.0.1:8000/tasks?status=pending&page=1&limit=10
```

**Expected Status:** 200 OK

**Assertions:**
- ✓ Status code is 200
- ✓ All tasks in response have status="pending"
- ✓ Pagination info accurate for filtered results

### Test 6.3: Filter by Priority

**Request:**
```
GET http://127.0.0.1:8000/tasks?priority=high
```

**Expected Status:** 200 OK

**Assertions:**
- ✓ All returned tasks have priority="high"

### Test 6.4: Filter by Owner

**Request:**
```
GET http://127.0.0.1:8000/tasks?owner=alice
```

**Expected Status:** 200 OK

**Assertions:**
- ✓ All returned tasks have owner="alice"

### Test 6.5: Combined Filters

**Request:**
```
GET http://127.0.0.1:8000/tasks?status=pending&priority=high&owner=alice
```

**Expected Status:** 200 OK

**Assertions:**
- ✓ All returned tasks match all three filters

### Test 6.6: Pagination

**Request:**
```
GET http://127.0.0.1:8000/tasks?page=1&limit=2
```

**Expected Status:** 200 OK

**Expected Response:**
```json
{
  "tasks": [...],
  "total": 3,
  "page": 1,
  "limit": 2,
  "total_pages": 2
}
```

**Assertions:**
- ✓ Max 2 results returned (limit=2)
- ✓ page=1 in response
- ✓ limit=2 in response
- ✓ total_pages calculated correctly (3 total / 2 per page = 2 pages)

### Test 6.7: Second Page

**Request:**
```
GET http://127.0.0.1:8000/tasks?page=2&limit=2
```

**Expected Status:** 200 OK

**Assertions:**
- ✓ Different results than page 1
- ✓ page=2 in response

### Test 6.8: Empty Result

**Request:**
```
GET http://127.0.0.1:8000/tasks?status=completed&owner=nonexistent
```

**Expected Status:** 200 OK

**Expected Response:**
```json
{
  "tasks": [],
  "total": 0,
  "page": 1,
  "limit": 10,
  "total_pages": 0
}
```

**Assertions:**
- ✓ Status code is 200 (not an error)
- ✓ tasks array is empty
- ✓ total=0

---

## 7. Task Update Tests

### Test 7.1: Full Update (PUT)

**Request:**
```
PUT http://127.0.0.1:8000/tasks/1
Content-Type: application/json

{
  "title": "Updated title",
  "description": "Updated description",
  "status": "in_progress",
  "priority": "medium"
}
```

**Expected Status:** 200 OK

**Expected Response:**
```json
{
  "id": 1,
  "title": "Updated title",
  "description": "Updated description",
  "status": "in_progress",
  "priority": "medium",
  "owner": "alice",
  "created_at": "2026-03-20T10:00:00",
  "updated_at": "2026-03-23T12:10:00"
}
```

**Assertions:**
- ✓ Status code is 200
- ✓ All fields updated correctly
- ✓ `updated_at` timestamp is newer than `created_at`
- ✓ `id` and `owner` unchanged

### Test 7.2: Partial Update (PATCH)

**Request:**
```
PATCH http://127.0.0.1:8000/tasks/1
Content-Type: application/json

{
  "status": "completed"
}
```

**Expected Status:** 200 OK

**Expected Response:**
```json
{
  "id": 1,
  "title": "Updated title",
  "description": "Updated description",
  "status": "completed",
  "priority": "medium",
  ...
}
```

**Assertions:**
- ✓ Status code is 200
- ✓ Only status field changed
- ✓ Other fields preserved
- ✓ `updated_at` timestamp updated

### Test 7.3: Partial Update - Priority Only

**Request:**
```
PATCH http://127.0.0.1:8000/tasks/1
Content-Type: application/json

{
  "priority": "high"
}
```

**Expected Status:** 200 OK

**Assertions:**
- ✓ Priority changed
- ✓ Status remains "completed"
- ✓ Title and description unchanged

### Test 7.4: Update Non-existent Task (404 Not Found)

**Request:**
```
PUT http://127.0.0.1:8000/tasks/999
Content-Type: application/json

{
  "title": "Updated"
}
```

**Expected Status:** 404 Not Found

**Expected Response:**
```json
{
  "error": "TaskNotFoundError",
  "message": "Task with id 999 not found",
  "status_code": 404
}
```

**Assertions:**
- ✓ Status code is 404
- ✓ Error type is "TaskNotFoundError"

---

## 8. Task Deletion Tests

### Test 8.1: Successful Deletion

**Request:**
```
DELETE http://127.0.0.1:8000/tasks/3
```

**Expected Status:** 200 OK

**Expected Response:**
```json
{
  "message": "Task with id 3 has been deleted"
}
```

**Assertions:**
- ✓ Status code is 200
- ✓ Message confirms deletion

### Test 8.2: Verify Deletion

After Test 8.1, verify the task is gone:

**Request:**
```
GET http://127.0.0.1:8000/tasks/3
```

**Expected Status:** 404 Not Found

**Assertions:**
- ✓ Task no longer exists
- ✓ Returns 404 error

### Test 8.3: Delete Non-existent Task

**Request:**
```
DELETE http://127.0.0.1:8000/tasks/999
```

**Expected Status:** 404 Not Found

**Expected Response:**
```json
{
  "error": "TaskNotFoundError",
  "message": "Task with id 999 not found",
  "status_code": 404
}
```

**Assertions:**
- ✓ Status code is 404
- ✓ Proper error response

---

## Testing Checklist

- [ ] Health check passes
- [ ] All 5 user registration tests pass
- [ ] All 3 user login tests pass
- [ ] All 3 user list tests pass
- [ ] All 5 task creation tests pass
- [ ] All 8 task list tests pass
- [ ] All 4 task update tests pass
- [ ] All 3 task deletion tests pass
- [ ] Logs were written to `task_management/logs/app.log`
- [ ] No passwords exposed in logs or responses

## Performance Notes

- Average response time: < 50ms
- Pagination works smoothly with large datasets
- Filters execute efficiently on in-memory JSON data

## Troubleshooting

**Issue:** Can't connect to API
- **Solution:** Ensure API is running with `uvicorn task_management.main:app --reload`

**Issue:** 422 Validation Errors
- **Solution:** Check request body format matches schema requirements

**Issue:** 409 Duplicate User
- **Solution:** Use unique usernames in tests

**Issue:** Empty response lists
- **Solution:** Normal behavior when no data matches filters

---

**All tests should pass for a fully functional API**
