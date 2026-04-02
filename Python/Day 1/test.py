class UserValidator:
    def validate(self,data):
        if '@' not in data["email"]:
            raise ValueError("Invalid Email")
        print("Validation Passed")

class UserStorage:
    def save(self,data):
        print("Data saved in user.json")

class UserNotifier:
    def notify(self, email):
        print(f"Welcome email sent to {email}")
    
def register_user(data):
    UserValidator().validate(data)
    UserStorage().save(data)
    UserNotifier().notify(data["email"])
    


data = {"username": "alice", "email": "alice@mail.com"} 
register_user(data) 
