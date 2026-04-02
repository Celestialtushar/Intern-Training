from models import User


# 🔹 CREATE
def create_user(session, username, email, password):
    user = User(username=username, email=email, password=password)
    session.add(user)
    session.commit()
    session.refresh(user)  # get generated ID

    return f"User '{username}' created with id {user.id}"


# 🔹 READ
def get_all_users(session):
    return session.query(User).all()


# 🔹 UPDATE
def update_user_email(session, username, new_email):
    user = session.query(User).filter_by(username=username).first()

    if not user:
        raise ValueError(f"User '{username}' not found")

    user.email = new_email
    session.commit()

    return f"Updated {username}'s email to {new_email}"


# 🔹 DELETE
def delete_user(session, username):
    user = session.query(User).filter_by(username=username).first()

    if not user:
        raise ValueError(f"User '{username}' not found")

    session.delete(user)
    session.commit()

    return f"User '{username}' deleted successfully"