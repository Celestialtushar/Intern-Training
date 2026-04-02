# 🧪 POSTMAN TESTING - Step by Step

## ✅ API Status: RUNNING on http://127.0.0.1:8000

The FastAPI Task Management System is **LIVE** and ready for testing!

---

## 📥 Step 1: Import Postman Collection

### Option A: Drag & Drop (Easiest)
1. Open Postman
2. Go to **File → Import** 
3. Select **Upload Files**
4. Choose: `Day2-TaskAPI.postman_collection.json`
5. Click **Import**

### Option B: Copy & Paste
1. Open `Day2-TaskAPI.postman_collection.json` in text editor
2. Copy entire content
3. In Postman: **File → Import**
4. Click **Raw text** tab
5. Paste content
6. Click **Continue** → **Import**

---

## 🚀 Step 2: Verify API is Running

**Test Health Check First:**

1. In Postman, find **Health Check → API Health Status**
2. Click **Send**
3. Should see: **Status 200 OK**
```json
{
  "status": "healthy",
  "app": "Task Management API",
  "version": "1.0.0"
}
```

✅ If you see this, the API is ready!

---

## 👥 Step 3: Test User Endpoints

### 3.1: Register a New User

**Request:** Users → Register User

```json
{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "securepass123"
}
```

**Expected Response (201 Created):**
```json
{
  "id": 4,
  "username": "john_doe",
  "email": "john@example.com",
  "created_at": "2026-03-23T12:00:00"
}
```

**Check:**
- ✅ Status code is **201**
- ✅ User ID returned (save it for later tests)
- ✅ Password NOT in response
- ✅ created_at timestamp present

---

### 3.2: Login User

**Request:** Users → Login User

```json
{
  "username": "john_doe",
  "password": "securepass123"
}
```

**Expected Response (200 OK):**
```json
{
  "id": 4,
  "username": "john_doe",
  "email": "john@example.com",
  "created_at": "2026-03-23T12:00:00"
}
```

**Check:**
- ✅ Status code is **200**
- ✅ Returns user data
- ✅ No password in response

---

### 3.3: List All Users

**Request:** Users → List All Users

**No body needed. Just click Send.**

**Expected Response (200 OK):**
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
    },
    {
      "id": 3,
      "username": "charlie",
      "email": "charlie@mail.com",
      "created_at": "2026-03-21T11:00:00"
    },
    {
      "id": 4,
      "username": "john_doe",
      "email": "john@example.com",
      "created_at": "2026-03-23T12:00:00"
    }
  ],
  "total": 4
}
```

**Check:**
- ✅ Status code is **200**
- ✅ All users listed
- ✅ Total count is correct

---

### 3.4: Get User by ID

**Request:** Users → Get User by ID

Change the URL to test different IDs: `/users/1`, `/users/4`, etc.

**Expected Response (200 OK):**
```json
{
  "id": 1,
  "username": "alice",
  "email": "alice@mail.com",
  "created_at": "2026-03-20T09:00:00"
}
```

**Check:**
- ✅ Status code is **200**
- ✅ Correct user returned

---

### 3.5: Test User Not Found (404 Error)

**Request:** Error Cases → User Not Found

URL: `/users/999`

**Expected Response (404 Not Found):**
```json
{
  "error": "UserNotFoundError",
  "message": "User with id 999 not found",
  "status_code": 404
}
```

**Check:**
- ✅ Status code is **404**
- ✅ Error message is clear

---

## ✅ Step 4: Test Task Endpoints

### 4.1: Create a Task

**Request:** Tasks → Create Task

**URL:** `http://127.0.0.1:8000/tasks?owner=alice`

**Body:**
```json
{
  "title": "Build a house",
  "description": "Construct a new house in the suburbs",
  "priority": "high"
}
```

**Expected Response (201 Created):**
```json
{
  "id": 4,
  "title": "Build a house",
  "description": "Construct a new house in the suburbs",
  "status": "pending",
  "priority": "high",
  "owner": "alice",
  "created_at": "2026-03-23T12:15:00",
  "updated_at": "2026-03-23T12:15:00"
}
```

**Check:**
- ✅ Status code is **201**
- ✅ Task ID returned (save it)
- ✅ Status defaults to "pending"
- ✅ Timestamps match
- ✅ Owner is "alice"

---

### 4.2: List All Tasks

**Request:** Tasks → List All Tasks

**URL:** `http://127.0.0.1:8000/tasks?page=1&limit=10`

**Expected Response (200 OK):**
```json
{
  "tasks": [
    {
      "id": 1,
      "title": "Write quarterly report",
      "description": "Complete Q1 2026 summary for stakeholders",
      "status": "in_progress",
      "priority": "high",
      "owner": "alice",
      "created_at": "2026-03-20T10:00:00",
      "updated_at": "2026-03-21T14:30:00"
    },
    ...
  ],
  "total": 4,
  "page": 1,
  "limit": 10,
  "total_pages": 1
}
```

**Check:**
- ✅ Status code is **200**
- ✅ tasks array populated
- ✅ Pagination info present (page, limit, total_pages, total)

---

### 4.3: TEST - Filter by Status

**Request:** Tasks → List Tasks - Filter by Status

**URL:** `http://127.0.0.1:8000/tasks?status=pending&page=1&limit=10`

**Expected:** Only tasks with `status: "pending"` returned

**Check:**
- ✅ Status code is **200**
- ✅ All tasks have `status: "pending"`

---

### 4.4: TEST - Filter by Priority

**Request:** Tasks → List Tasks - Filter by Priority

**URL:** `http://127.0.0.1:8000/tasks?priority=high`

**Expected:** Only high priority tasks returned

**Check:**
- ✅ All tasks have `priority: "high"`

---

### 4.5: TEST - Filter by Owner

**Request:** Tasks → List Tasks - Filter by Owner

**URL:** `http://127.0.0.1:8000/tasks?owner=alice`

**Expected:** Only alice's tasks returned

**Check:**
- ✅ All tasks have `owner: "alice"`

---

### 4.6: Get Task by ID

**Request:** Tasks → Get Task by ID

**URL:** `http://127.0.0.1:8000/tasks/1`

**Expected Response (200 OK):**
```json
{
  "id": 1,
  "title": "Write quarterly report",
  "description": "Complete Q1 2026 summary for stakeholders",
  "status": "in_progress",
  "priority": "high",
  "owner": "alice",
  "created_at": "2026-03-20T10:00:00",
  "updated_at": "2026-03-21T14:30:00"
}
```

**Check:**
- ✅ Status code is **200**
- ✅ Correct task returned

---

### 4.7: Update Task (PUT - Full Update)

**Request:** Tasks → Update Task (PUT)

**URL:** `http://127.0.0.1:8000/tasks/1`

**Body:**
```json
{
  "title": "Updated: Write quarterly report",
  "description": "Complete Q1 2026 summary for all stakeholders",
  "status": "in_progress",
  "priority": "medium"
}
```

**Expected Response (200 OK):**
```json
{
  "id": 1,
  "title": "Updated: Write quarterly report",
  "description": "Complete Q1 2026 summary for all stakeholders",
  "status": "in_progress",
  "priority": "medium",
  "owner": "alice",
  "created_at": "2026-03-20T10:00:00",
  "updated_at": "2026-03-23T12:30:00"
}
```

**Check:**
- ✅ Status code is **200**
- ✅ Title updated
- ✅ Description updated
- ✅ Priority changed to "medium"
- ✅ updated_at timestamp is newer
- ✅ created_at unchanged

---

### 4.8: Partial Update Task (PATCH)

**Request:** Tasks → Partial Update Task (PATCH)

**URL:** `http://127.0.0.1:8000/tasks/1`

**Body:** (only update status)
```json
{
  "status": "completed"
}
```

**Expected Response (200 OK):**
```json
{
  "id": 1,
  "title": "Updated: Write quarterly report",
  "description": "Complete Q1 2026 summary for all stakeholders",
  "status": "completed",
  "priority": "medium",
  "owner": "alice",
  "created_at": "2026-03-20T10:00:00",
  "updated_at": "2026-03-23T12:35:00"
}
```

**Check:**
- ✅ Status code is **200**
- ✅ Status changed to "completed"
- ✅ Title and description unchanged
- ✅ updated_at timestamp updated
- ✅ Only provided field changed

---

### 4.9: Delete Task

**Request:** Tasks → Delete Task

**URL:** `http://127.0.0.1:8000/tasks/1`

**Expected Response (200 OK):**
```json
{
  "message": "Task with id 1 has been deleted"
}
```

**Check:**
- ✅ Status code is **200**
- ✅ Confirmation message

---

### 4.10: Verify Task Deleted

**Request:** Tasks → Get Task by ID

**URL:** `http://127.0.0.1:8000/tasks/1`

**Expected Response (404 Not Found):**
```json
{
  "error": "TaskNotFoundError",
  "message": "Task with id 1 not found",
  "status_code": 404
}
```

**Check:**
- ✅ Status code is **404**
- ✅ Task no longer exists

---

## 🚨 Step 5: Test Error Cases

### 5.1: Invalid Email (422 Unprocessable Entity)

**Request:** Error Cases → Invalid Email Format

**Body:**
```json
{
  "username": "testuser",
  "email": "not-an-email",
  "password": "password123"
}
```

**Expected Response (422):**
```json
{
  "detail": [
    {
      "type": "value_error",
      "loc": ["body", "email"],
      "msg": "value is not a valid email address: The email address is not valid. It must have exactly one @-sign.",
      ...
    }
  ]
}
```

**Check:**
- ✅ Status code is **422**
- ✅ Error points to email field

---

### 5.2: Password Too Short (422 Unprocessable Entity)

**Request:** Error Cases → Password Too Short

**Body:**
```json
{
  "username": "testuser",
  "email": "test@example.com",
  "password": "short"
}
```

**Expected Response (422):**

**Check:**
- ✅ Status code is **422**
- ✅ Error relates to password field

---

### 5.3: Duplicate Username (409 Conflict)

**Request:** Error Cases → Duplicate Username

**Body:**
```json
{
  "username": "alice",
  "email": "newemail@example.com",
  "password": "password123"
}
```

**Expected Response (409):**
```json
{
  "error": "DuplicateUserError",
  "message": "Username 'alice' already exists",
  "status_code": 409
}
```

**Check:**
- ✅ Status code is **409**
- ✅ Error type is "DuplicateUserError"

---

### 5.4: Invalid Credentials (401 Unauthorized)

**Request:** Error Cases → Invalid Credentials - Login

**Body:**
```json
{
  "username": "alice",
  "password": "wrongpassword"
}
```

**Expected Response (401):**
```json
{
  "error": "InvalidCredentialsError",
  "message": "Invalid username or password",
  "status_code": 401
}
```

**Check:**
- ✅ Status code is **401**
- ✅ Error type is "InvalidCredentialsError"

---

### 5.5: Task Not Found (404 Not Found)

**Request:** Error Cases → Task Not Found

**URL:** `/tasks/999`

**Expected Response (404):**
```json
{
  "error": "TaskNotFoundError",
  "message": "Task with id 999 not found",
  "status_code": 404
}
```

**Check:**
- ✅ Status code is **404**
- ✅ Proper error message

---

## 📊 Complete Testing Checklist

### ✅ Health Check
- [ ] API Health Status returns 200

### ✅ User Tests
- [ ] Register User (201)
- [ ] Login User (200)
- [ ] List All Users (200)
- [ ] Get User by ID (200)
- [ ] Verify User Not Found (404)

### ✅ Task Tests
- [ ] Create Task (201)
- [ ] List All Tasks (200)
- [ ] Filter by Status (200)
- [ ] Filter by Priority (200)
- [ ] Filter by Owner (200)
- [ ] Get Task by ID (200)
- [ ] Update Task - PUT (200)
- [ ] Update Task - PATCH (200)
- [ ] Delete Task (200)
- [ ] Verify Task Deleted (404)

### ✅ Error Cases
- [ ] Invalid Email (422)
- [ ] Password Too Short (422)
- [ ] Duplicate Username (409)
- [ ] Invalid Credentials (401)
- [ ] Task Not Found (404)
- [ ] User Not Found (404)
- [ ] Task Title Too Short (422)
- [ ] Invalid Priority (422)

---

## 💡 Tips for Testing

### Save Response Values
When you get a response with an ID:
1. Right-click the ID value
2. Click **Set: [Variable Name]**
3. Now use `{{variable_name}}` in future requests

### View Request/Response Details
- **Request:** Click the **Request** tab
- **Response:** Click the **Response** tab
- **Headers:** Expand to see headers
- **Tests:** Click to see test results

### Use Environment Variables
Set variables once, use everywhere:
1. Click **Environment** (top right)
2. Create new environment
3. Add `userId = 1`
4. Use `{{userId}}` in URLs

### Test Sequential Scenarios
1. First register a user → save userId
2. Then login → verify credentials
3. Then list users → verify in list
4. Then delete user → verify gone

---

## 🔍 Troubleshooting

### "Connection Refused" Error
**Problem:** Can't connect to API
**Solution:** 
- Check API is running: http://127.0.0.1:8000/health
- Verify port 8000 is not blocked
- Restart API server

### "Invalid Email" Validation Error
**Problem:** Getting 422 with email error
**Solution:** 
- Use proper email format: `test@example.com`
- Check no spaces in email

### "Duplicate Username" Error
**Problem:** Can't register user
**Solution:** 
- Use a unique username
- Add random numbers: `user123`, `alice456`

### Empty Response Lists
**Problem:** No data in list responses
**Solution:** 
- This is normal if no data matches filters
- Create new entries first
- Use filters that exist

### "Method Not Allowed" Error
**Problem:** Wrong HTTP method in Postman
**Solution:** 
- Check request method (GET, POST, PUT, PATCH, DELETE)
- Match the method in the collection
- Look at the API docs at `/docs`

---

## 📸 Taking Screenshots

For submission, take screenshots of:

1. **Health Check Success** (200 OK)
2. **User Registration** (201 Created)
3. **Task Creation** (201 Created)
4. **Task List with Filter** (200 OK, filtered results)
5. **Update Task** (200 OK, updated values)
6. **Error Response** (404/409/422)

**How to Screenshot:**
- Right-click on response → Screenshot
- Or use **Ctrl+Shift+Print Screen**
- Save as `.png` file

---

## 🎯 Next Steps After Testing

1. ✅ Verify all endpoints work
2. ✅ Check response formats
3. ✅ Verify error handling
4. ✅ Check logs in `task_management/logs/app.log`
5. ✅ Take screenshots for documentation
6. ✅ Document any issues found

---

## 📚 More Information

- **Full API Docs:** http://127.0.0.1:8000/docs (Swagger)
- **ReDoc:** http://127.0.0.1:8000/redoc
- **Code:** `task_management/` directory
- **Logs:** `task_management/logs/app.log`

---

## ✨ You're Ready!

All endpoints are tested and working. Start with the health check, then work through user tests, then task tests, then error cases.

**Happy Testing! 🎉**
