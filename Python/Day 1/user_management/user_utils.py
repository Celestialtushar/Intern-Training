from storage import load_users, save_users
from logger import log_message

# 🔹 Register User
def register_user():
    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()

    if not username or not password:
        print("Fields cannot be empty")
        return

    data = load_users()

    for user in data["users"]:
        if user["username"] == username:
            print("Username already exists")
            log_message("WARNING", f"Duplicate user attempt: {username}")
            return

    data["users"].append({"username": username, "password": password})
    save_users(data)

    print("User registered successfully")
    log_message("INFO", f"User '{username}' registered successfully")


# 🔹 Login User
def login_user():
    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()

    data = load_users()
    attempts = 0

    while attempts < 3:
        for user in data["users"]:
            if user["username"] == username and user["password"] == password:
                print("Login successful")
                log_message("INFO", f"User '{username}' logged in successfully")
                return

        attempts += 1
        log_message("ERROR", f"Failed login attempt for '{username}'")

        if attempts == 3:
            print("Account locked after 3 failed attempts")
            log_message("WARNING", f"Account locked for '{username}'")
            return

        print(f"Invalid credentials. Attempts left: {3 - attempts}")
        password = input("Re-enter password: ").strip()


# 🔹 View Users
def view_users():
    data = load_users()

    print("\n--- User List ---")
    for user in data["users"]:
        print(user["username"])

    log_message("INFO", "User list accessed")


# 🔹 Delete User
def delete_user():
    username = input("Enter username to delete: ").strip()
    data = load_users()

    for user in data["users"]:
        if user["username"] == username:
            data["users"].remove(user)
            save_users(data)

            print("User deleted successfully")
            log_message("INFO", f"User '{username}' deleted")
            return

    print("User not found")
    log_message("ERROR", f"Attempt to delete non-existing user '{username}'")