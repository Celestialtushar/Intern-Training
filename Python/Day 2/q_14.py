from fastapi import Request
from fastapi.responses import JSONResponse

class TaskNotFoundError(Exception):
    def __init__(self, task_id):
        self.task_id = task_id

async def task_exception_handler(request: Request, exc: TaskNotFoundError):
    return JSONResponse(
        status_code=404,
        content={
            "error": "TaskNotFoundError",
            "message": f"Task with id {exc.task_id} not found",
            "status_code": 404
        }
    )