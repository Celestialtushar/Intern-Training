from fastapi import FastAPI, HTTPException
from typing import List
from pydantic import BaseModel, Field

app = FastAPI()

tasks = []
task_id_counter = 1

class TaskCreate(BaseModel):
    title: str
    description: str
    status: str = Field(pattern="^(pending|in_progress|completed)$")

class TaskResponse(TaskCreate):
    id: int

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/tasks", response_model=TaskResponse, status_code=201)
def create_task(task: TaskCreate):
    global task_id_counter
    new_task = task.dict()
    new_task["id"] = task_id_counter
    task_id_counter += 1
    tasks.append(new_task)
    return new_task

@app.get("/tasks", response_model=List[TaskResponse])
def get_tasks(status: str = None):
    if status:
        return [t for t in tasks if t["status"] == ]
    return tasks

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for t in tasks:
        if t["id"] == task_id:
            return t
    raise HTTPException(status_code=404, detail="Task not found")

@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: TaskCreate):
    for t in tasks:
        if t["id"] == task_id:
            t.update(task.dict())
            return t
    raise HTTPException(status_code=404, detail="Task not found")

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    global tasks
    for t in tasks:
        if t["id"] == task_id:
            tasks = [x for x in tasks if x["id"] != task_id]
            return {"message": "Deleted"}
    raise HTTPException(status_code=404, detail="Task not found")