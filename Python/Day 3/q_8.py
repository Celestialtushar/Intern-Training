from models import User, Task

def create_user_with_tasks(session, username, email, password, task_titles):
    try:
        # Create user
        user = User(username=username, email=email, password=password)
        session.add(user)
        session.flush()  # ensures user.id is available before commit

        # Create tasks linked to user
        tasks = [
            Task(title=title, status="pending", owner_id=user.id)
            for title in task_titles
        ]
        session.add_all(tasks)

        # Commit entire transaction
        session.commit()

        return f"Transaction successful: User '{username}' created with {len(tasks)} tasks"

    except Exception as e:
        session.rollback()
        return (
            f"Transaction rolled back: {str(e)}\n"
            f"{email} was NOT saved"
        )