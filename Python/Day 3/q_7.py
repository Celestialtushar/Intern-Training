from models import User, Task
from sqlalchemy import asc, desc


# 1. Filter by status
def get_tasks_by_status(session, status):
    return session.query(Task).filter_by(status=status).all()


# 2. Sorting
def get_tasks_sorted(session, sort_by="created_at", order="asc"):
    column = getattr(Task, sort_by)  # dynamic column selection
    
    if order == "desc":
        return session.query(Task).order_by(desc(column)).all()
    else:
        return session.query(Task).order_by(asc(column)).all()


# 3. Pagination
def get_tasks_paginated(session, page=1, limit=10):
    return (
        session.query(Task)
        .offset((page - 1) * limit)
        .limit(limit)
        .all()
    )


# 4. User with tasks (relationship)
def get_user_with_tasks(session, username):
    user = session.query(User).filter_by(username=username).first()
    
    if not user:
        return None  # or raise error if required
    
    return user